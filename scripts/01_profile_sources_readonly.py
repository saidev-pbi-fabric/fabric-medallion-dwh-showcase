"""
What:          Profiles the 6 source CSV files (CRM and ERP) with counting code, never guesses.
               Checks file format, schema, nulls, whitespace, duplicates, key uniqueness,
               bad values, date validity and key matches between files (orphans).
               Read-only: it changes no data file.
Prerequisites: Python 3 with pandas. The CSV files in data/raw/source_crm and data/raw/source_erp.
How to run:    python scripts/01_profile_sources_readonly.py
Expected:      Writes docs/profile/profile_facts.json and prints a short summary per table.
"""
import json
import re
from datetime import date
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "docs" / "profile" / "profile_facts.json"

FILES = {
    "crm_cust_info": ("source_crm/cust_info.csv", ["cst_id"]),
    "crm_prd_info": ("source_crm/prd_info.csv", ["prd_id"]),
    "crm_sales_details": ("source_crm/sales_details.csv", ["sls_ord_num", "sls_prd_key"]),
    "erp_cust_az12": ("source_erp/CUST_AZ12.csv", ["CID"]),
    "erp_loc_a101": ("source_erp/LOC_A101.csv", ["CID"]),
    "erp_px_cat_g1v2": ("source_erp/PX_CAT_G1V2.csv", ["ID"]),
}


def file_format(path):
    raw = path.read_bytes()
    try:
        raw.decode("utf-8")
        enc = "utf-8"
    except UnicodeDecodeError:
        enc = "not utf-8"
    return {
        "bytes": len(raw),
        "encoding": enc,
        "bom": raw.startswith(b"\xef\xbb\xbf"),
        "line_ending": "CRLF" if b"\r\n" in raw else "LF",
        "quoted_fields": raw.count(b'"'),
    }


def infer_type(s):
    v = s.dropna()
    v = v[v.str.strip() != ""]
    if v.empty:
        return "empty"
    t = v.str.strip()
    if t.str.fullmatch(r"-?\d+").all():
        if t.str.fullmatch(r"\d{8}").mean() > 0.9:
            return "int (yyyymmdd date?)"
        return "int"
    if t.str.fullmatch(r"-?\d+(\.\d+)?").all():
        return "decimal"
    if t.str.fullmatch(r"\d{4}-\d{2}-\d{2}").all():
        return "date yyyy-mm-dd"
    return "text"


def column_profile(s):
    nulls = int(s.isna().sum())
    nonnull = s.dropna()
    empty = int((nonnull.str.strip() == "").sum())
    ws = int((nonnull != nonnull.str.strip()).sum())
    distinct = int(nonnull.str.strip().nunique())
    top = nonnull.str.strip().value_counts().head(12)
    return {
        "type": infer_type(s),
        "nulls": nulls,
        "empty_strings": empty,
        "leading_trailing_spaces": ws,
        "distinct": distinct,
        "top_values": {k: int(v) for k, v in top.items()} if distinct <= 12 else None,
        "min_len": int(nonnull.str.len().min()) if len(nonnull) else None,
        "max_len": int(nonnull.str.len().max()) if len(nonnull) else None,
    }


def main():
    facts = {"tables": {}, "checks": {}}
    df = {}
    for name, (rel, pk) in FILES.items():
        p = RAW / rel
        d = pd.read_csv(p, dtype=str, keep_default_na=False, na_values=[""])
        df[name] = d
        has_key = d[pk].notna().all(axis=1)
        keyed = d.loc[has_key, pk]
        facts["tables"][name] = {
            "file": rel,
            "format": file_format(p),
            "rows": len(d),
            "columns": list(d.columns),
            "primary_key": pk,
            "pk_nulls": int((~has_key).sum()),
            # duplicates are counted on rows WITH a key only, row-wise on the key columns
            "pk_duplicate_rows": int(keyed.duplicated(keep=False).sum()),
            "pk_duplicate_keys": int(keyed[keyed.duplicated()].drop_duplicates().shape[0]),
            "exact_duplicate_rows": int(d.duplicated().sum()),
            "column_profile": {c: column_profile(d[c]) for c in d.columns},
        }

    c = facts["checks"]
    cust, prd, sls = df["crm_cust_info"], df["crm_prd_info"], df["crm_sales_details"]
    az, loc, cat = df["erp_cust_az12"], df["erp_loc_a101"], df["erp_px_cat_g1v2"]

    # Customer history: same cst_id more than once, compare create dates
    dup = cust[cust["cst_id"].notna() & cust["cst_id"].duplicated(keep=False)]
    ex = dup.sort_values("cst_id").head(9).copy()
    for col in ("cst_firstname", "cst_lastname"):  # mask names before they reach any file
        ex[col] = ex[col].map(lambda v: None if pd.isna(v) else v.strip()[:1] + "***")
    c["cust_duplicate_id_examples"] = ex.astype(object).where(ex.notna(), None).to_dict("records")

    # Sales dates stored as integers yyyymmdd
    valid = {}
    for col in ["sls_order_dt", "sls_ship_dt", "sls_due_dt"]:
        v = sls[col].fillna("")
        parsed = pd.to_datetime(v.where(v.str.len() == 8), format="%Y%m%d", errors="coerce")
        valid[col] = parsed  # only 8-digit values that parse; reused below
        c[f"{col}_invalid"] = {
            "zero": int((v == "0").sum()),
            "wrong_length": int(((v.str.len() != 8) & (v != "0")).sum()),
            "unparseable_8_digit": int(((v.str.len() == 8) & parsed.isna()).sum()),
            "invalid_total": int(parsed.isna().sum()),
            "min": str(parsed.min().date()) if parsed.notna().any() else None,
            "max": str(parsed.max().date()) if parsed.notna().any() else None,
            "examples": v[parsed.isna()].head(5).tolist(),
        }
    o, s, du = valid["sls_order_dt"], valid["sls_ship_dt"], valid["sls_due_dt"]
    c["order_after_ship_or_due"] = int(((o > s) | (o > du)).sum())

    # Sales = quantity * price
    sales = pd.to_numeric(sls["sls_sales"], errors="coerce")
    qty = pd.to_numeric(sls["sls_quantity"], errors="coerce")
    price = pd.to_numeric(sls["sls_price"], errors="coerce")
    complete = sales.notna() & qty.notna() & price.notna()
    mismatch = complete & (sales != qty * price)  # one rule: signed values, complete rows only
    c["sales_math"] = {
        "sales_null": int(sales.isna().sum()),
        "sales_zero_or_negative": int((sales <= 0).sum()),
        "price_null": int(price.isna().sum()),
        "price_zero_or_negative": int((price <= 0).sum()),
        "quantity_zero_or_negative": int((qty <= 0).sum()),
        "complete_rows_where_sales_not_equal_qty_x_price": int(mismatch.sum()),
        "rows_with_any_sales_issue": int(
            (~complete | (sales <= 0) | (price <= 0) | (qty <= 0) | mismatch).sum()
        ),
    }

    # Product cost and dates
    cost = pd.to_numeric(prd["prd_cost"], errors="coerce")
    ps = pd.to_datetime(prd["prd_start_dt"], errors="coerce")
    pe = pd.to_datetime(prd["prd_end_dt"], errors="coerce")
    c["product"] = {
        "cost_null": int(cost.isna().sum()),
        "cost_negative": int((cost < 0).sum()),
        "end_before_start": int((pe < ps).sum()),
        "end_not_null": int(pe.notna().sum()),
        "end_null": int(pe.isna().sum()),
        "prd_key_versions": int(prd["prd_key"].duplicated(keep=False).sum()),
    }

    # Birth dates
    # yyyy-mm-dd strings sort like dates, and year 9999 stays visible (no datetime overflow)
    as_of = date.today().isoformat()
    bd_all = az["BDATE"].dropna().str.strip()

    def is_iso(v):
        try:
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", v) is None:
                return False
            date.fromisoformat(v)
            return True
        except ValueError:
            return False

    ok = bd_all.map(is_iso)
    bd = bd_all[ok]
    c["birthdate"] = {
        "as_of": as_of,
        "malformed": int((~ok).sum()),
        "future": int((bd > as_of).sum()),
        "before_1924": int((bd < "1924-01-01").sum()),
        "min": bd.min(),
        "max": bd.max(),
    }

    # Key matches between files: raw match first, then after a visible normalization
    def match(child, parent, label, rule):
        ch = child.dropna()
        pa = set(parent.dropna())
        return {
            "rule": rule,
            "child_rows": int(len(ch)),
            "orphans": int((~ch.isin(pa)).sum()),
            "orphan_examples": ch[~ch.isin(pa)].head(5).tolist(),
        }

    cst_key = cust["cst_key"].str.strip()
    c["key_match"] = {
        "sales.sls_cust_id -> cust.cst_id (raw)": match(sls["sls_cust_id"], cust["cst_id"], "", "as is"),
        "sales.sls_prd_key -> prd.prd_key (raw)": match(sls["sls_prd_key"], prd["prd_key"], "", "as is"),
        "sales.sls_prd_key -> prd.prd_key[6:]": match(
            sls["sls_prd_key"], prd["prd_key"].str[6:], "", "drop first 6 chars of prd_key"),
        "erp_cust.CID -> cust.cst_key (raw)": match(az["CID"], cst_key, "", "as is"),
        "erp_cust.CID minus 'NAS' -> cust.cst_key": match(
            az["CID"].str.replace(r"^NAS", "", regex=True), cst_key, "", "remove leading NAS"),
        "erp_loc.CID -> cust.cst_key (raw)": match(loc["CID"], cst_key, "", "as is"),
        "erp_loc.CID minus '-' -> cust.cst_key": match(
            loc["CID"].str.replace("-", "", regex=False), cst_key, "", "remove '-'"),
        "prd.prd_key[:5] '-'->'_' -> erp_cat.ID": match(
            prd["prd_key"].str[:5].str.replace("-", "_"), cat["ID"], "", "first 5 chars, '-' to '_'"),
    }

    # Personal data candidates
    c["personal_data_columns"] = ["cst_firstname", "cst_lastname", "BDATE", "GEN", "cst_gndr", "CNTRY"]

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(facts, indent=1, default=str, allow_nan=False), encoding="utf-8")
    for n, t in facts["tables"].items():
        print(f"{n}: rows={t['rows']} pk_dup_rows={t['pk_duplicate_rows']} pk_nulls={t['pk_nulls']} exact_dups={t['exact_duplicate_rows']}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
