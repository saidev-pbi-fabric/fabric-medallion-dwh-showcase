"""
What:          Builds the data profile web page from docs/profile/profile_facts.json.
               Profile counts come from the facts file. Names and birth dates are masked.
Prerequisites: Run scripts/01_profile_sources_readonly.py first.
How to run:    python scripts/02_build_profile_report.py
Expected:      Writes docs/profile/profile_report.html (open it in Edge).
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FACTS = json.loads((ROOT / "docs" / "profile" / "profile_facts.json").read_text(encoding="utf-8"))
OUT = ROOT / "docs" / "profile" / "profile_report.html"
T, C = FACTS["tables"], FACTS["checks"]
km = C["key_match"]
OD, SM, PR = C["sls_order_dt_invalid"], C["sales_math"], C["product"]
CAT = next(v for k, v in km.items() if k.endswith("erp_cat.ID"))

# Ranked findings: (severity, title, rows affected, fact, decision needed, goes to)
FINDINGS = [
    ("critical", "Customer ID is not unique", f"{T['crm_cust_info']['pk_duplicate_rows']} rows",
     "The same cst_id appears 2 or 3 times. The older rows have more empty values than the newest row (see the example below).",
     "Keep only the newest row per cst_id (by cst_create_date)?", "pipeline (silver)"),
    ("critical", "Customer ID is null", f"{T['crm_cust_info']['pk_nulls']} rows",
     "Rows with no cst_id cannot join to sales.", "Drop these rows in silver, or quarantine them?", "pipeline + contract"),
    ("critical", "Order date is invalid", f"{OD['invalid_total']} rows",
     f"{OD['zero']} values are 0, {OD['wrong_length']} have the wrong length, {OD['unparseable_8_digit']} have 8 digits but are not a date. Dates are stored as integers yyyymmdd.",
     "Set invalid dates to NULL in silver?", "pipeline + contract"),
    ("critical", "Sales values are missing or do not add up", f"{SM['rows_with_any_sales_issue']} rows",
     f"{SM['sales_null']} null sales, {SM['sales_zero_or_negative']} zero or negative sales, "
     f"{SM['price_null']} null prices, {SM['price_zero_or_negative']} zero or negative prices, "
     f"{SM['quantity_zero_or_negative']} zero or negative quantities, "
     f"{SM['complete_rows_where_sales_not_equal_qty_x_price']} complete rows where sales is not quantity x price.",
     "Which value does the business trust: sales or price? Recalculate the other one?", "business question"),
    ("warning", "Product end date before start date", f"{PR['end_before_start']} rows",
     (f"All {PR['end_not_null']} rows with an end date have it before the start date, so the pattern is systematic. "
      if PR["end_before_start"] == PR["end_not_null"] > 0
      else f"{PR['end_before_start']} of {PR['end_not_null']} rows with an end date have it before the start date. ")
     +
     f"{PR['prd_key_versions']} rows share a prd_key: a product has several versions (history).",
     "Rebuild end dates from the next version's start date?", "pipeline (silver)"),
    ("warning", "Birth dates out of range", f"{C['birthdate']['future'] + C['birthdate']['before_1924']} rows",
     f"{C['birthdate']['future']} after {C['birthdate']['as_of']} (max {C['birthdate']['max']}), {C['birthdate']['before_1924']} before 1924.",
     "Set future birth dates to NULL? Keep very old ones?", "business question"),
    ("warning", "Inconsistent codes for one meaning", "several columns",
     "Gender: M/F in CRM, Male/Female/M/F/blank in ERP. Country: USA, US, United States. Product line: R/M/S/T with spaces.",
     "Agree one standard value per meaning (for example 'Male', 'United States').", "contract"),
    ("warning", "Keys need a fix before they join", "3 key pairs",
     "ERP customer IDs have a 'NAS' prefix on some rows, location IDs have a '-', sales product keys match prd_key only after its first 6 characters.",
     "Apply the key rules shown under Relationships in silver.", "pipeline (silver)"),
    ("warning", "Leading and trailing spaces", "names and codes",
     f"{T['crm_cust_info']['column_profile']['cst_firstname']['leading_trailing_spaces']} first names, "
     f"{T['crm_cust_info']['column_profile']['cst_lastname']['leading_trailing_spaces']} last names, "
     f"{T['crm_prd_info']['column_profile']['prd_line']['leading_trailing_spaces']} product lines.",
     "TRIM all text columns in silver.", "pipeline (silver)"),
    ("info", "Missing gender in CRM", f"{T['crm_cust_info']['column_profile']['cst_gndr']['nulls']} rows",
     "ERP has a gender for many of these customers.", "Use ERP gender when CRM gender is missing?", "business question"),
]
if CAT["orphans"]:
    FINDINGS.append(("info", "Products with no category", f"{CAT['orphans']} rows",
                     f"Category prefix {', '.join(sorted(set(CAT['orphan_examples'])))} is not in the category file.",
                     "Accept a missing category, or ask the source?", "contract"))
if C["birthdate"]["malformed"]:
    FINDINGS.append(("warning", "Birth dates in a wrong format", f"{C['birthdate']['malformed']} rows",
                     "These BDATE values are not in the exact YYYY-MM-DD shape, so the range checks skip them.",
                     "Set them to NULL in silver, or ask the source to fix the format?", "pipeline + contract"))
FINDINGS.sort(key=lambda f: ('critical','warning','info').index(f[0]))

MASKED = "masked (personal data)"
MASKED_COLUMNS = (set(C["personal_data_columns"]) - {"GEN", "cst_gndr", "CNTRY"}) | {
    "cst_firstname", "cst_lastname", "BDATE",
}
# The facts schema has a distinct count but no low-cardinality flag.
LOW_CARDINALITY_LIMIT = 20


def esc(value):
    return html.escape(str(value))


def cell(value):
    if value is None:
        return '<span class="muted">null</span>'
    if isinstance(value, int):
        return esc(f"{value:,}")
    return esc(value)


def table(title, headers, rows, *, numeric=(), markup=()):
    """Escape raw cells. Markup columns accept only HTML built by this script."""
    heading = "".join(
        f'<th scope="col" class="{"num" if index in numeric else ""}">{esc(label)}</th>'
        for index, label in enumerate(headers)
    )
    body = []
    for row in rows:
        cells = []
        for index, value in enumerate(row):
            css = "num" if index in numeric else ""
            content = value if index in markup else cell(value)
            cells.append(f'<td class="{css}">{content}</td>')
        body.append("<tr>" + "".join(cells) + "</tr>")
    return (
        f'<div class="table-scroll" tabindex="0" role="region" aria-label="{esc(title)}">'
        f'<table class="t"><thead><tr>{heading}</tr></thead>'
        f'<tbody>{"".join(body)}</tbody></table></div>'
    )


def bar(value, maximum):
    fill = ""
    if value > 0 and maximum > 0:
        width = esc(f"{value / maximum * 100:.12f}".rstrip("0").rstrip("."))
        fill = f'<div class="bar-fill" style="width:{width}%"></div>'
    return (
        f'<div class="measure"><div class="bar-track" aria-hidden="true">{fill}</div>'
        f'<span class="count">{cell(value)}</span></div>'
    )


def chart(entries):
    entries = list(entries)
    maximum = max((value for _, value in entries), default=0)
    rows = "".join(
        f'<li class="bar-row"><span class="bar-label">{esc(label)}</span>{bar(value, maximum)}</li>'
        for label, value in entries
    )
    return f'<ul class="chart" role="list">{rows}</ul>'


def section(title, body, summary=None):
    lead = f'<p class="one">{esc(summary)}</p>' if summary else ""
    return f'<section class="s"><h2>{esc(title)}</h2>{lead}<div class="vis">{body}</div></section>'


def decisions(findings):
    items = "".join(
        f"<li><strong>{esc(title)}</strong><br>{esc(decision)}</li>"
        for _, title, _, _, decision, _ in findings
    )
    return f'<ul class="copy">{items}</ul>'


total_rows = sum(t["rows"] for t in T.values())
kpis = [
    ("files", len(T), ""),
    ("rows", total_rows, ""),
    ("critical", sum(f[0] == "critical" for f in FINDINGS), "critical"),
    ("warnings", sum(f[0] == "warning" for f in FINDINGS), "warning"),
    ("info", sum(f[0] == "info" for f in FINDINGS), "info"),
]
parts = [
    '<dl class="kpis">' + "".join(
        f'<div class="kpi"><dt>{esc(label)}</dt><dd class="{esc(css)}">{cell(value)}</dd></div>'
        for label, value, css in kpis
    ) + "</dl>"
]

birthdate = C["birthdate"]
customer = T["crm_cust_info"]
duplicate_keys = customer["pk_duplicate_keys"]
extra_duplicate_rows = customer["pk_duplicate_rows"] - 2 * duplicate_keys
key_fixes = sum(
    match["rule"] != "as is" and not pair.endswith("erp_cat.ID")
    for pair, match in km.items()
)
finding_rows = []
for severity, title, affected, fact, decision, target in FINDINGS:
    if title == "Customer ID is not unique":
        # Two rows per duplicate key plus one extra fixes the exact multiplicities.
        if duplicate_keys > 1 and extra_duplicate_rows == 1:
            repeats = f"2 or {2 + extra_duplicate_rows} times"
        else:
            repeats = "more than once"
        fact = fact.replace("2 or 3 times", repeats, 1)
    elif title == "Keys need a fix before they join":
        affected = f"{key_fixes} key pairs"
    elif title == "Birth dates out of range":
        fact = fact.replace(f"(max {birthdate['max']})", f"(max {MASKED})", 1)
    severity_tag = f'<span class="tag {esc(severity)}">{esc(severity)}</span>'
    finding_rows.append((severity_tag, title, affected, fact, decision, target))
parts.append(section("Findings, ranked", table(
    "Ranked findings", ("Severity", "Finding", "Rows", "Fact", "Decision needed", "Goes to"),
    finding_rows, markup=(0,),
)))

max_rows = max((t["rows"] for t in T.values()), default=0)
parts.append(section("Tables and keys", table(
    "Tables and keys",
    ("Table", "File", "Rows", "Columns", "Key", "Key nulls", "Key duplicate rows", "Exact duplicate rows"),
    (
        (name, t["file"], bar(t["rows"], max_rows), len(t["columns"]), ", ".join(t["primary_key"]),
         t["pk_nulls"], t["pk_duplicate_rows"], t["exact_duplicate_rows"])
        for name, t in T.items()
    ),
    numeric=(3, 5, 6, 7), markup=(2,),
)))

format_rows = []
for name, t in T.items():
    fmt = t["format"]
    format_rows.append((name, fmt["encoding"], "yes" if fmt["bom"] else "no", fmt["line_ending"],
                        fmt["quoted_fields"], fmt["bytes"]))
parts.append(section("File format", table(
    "File format", ("Table", "Encoding", "BOM", "Line ending", "Quote characters", "Bytes"),
    format_rows, numeric=(4, 5),
), "All files use a comma delimiter and a header row. Empty fields are the only null token."))

for name, t in T.items():
    column_rows = []
    value_charts = []
    for column, profile in t["column_profile"].items():
        top_values = profile["top_values"]
        if column in MASKED_COLUMNS:
            values = MASKED
        else:
            counts = [(value or "(blank)", count) for value, count in (top_values or {}).items()]
            values = ", ".join(f"{value}: {count:,}" for value, count in counts)
            if counts and profile["distinct"] <= LOW_CARDINALITY_LIMIT:
                value_charts.append(
                    f'<div class="value-chart"><h3>{esc(column)}</h3>'
                    + chart(counts)
                    + "</div>"
                )
        column_rows.append((column, profile["type"], profile["nulls"],
                            profile["leading_trailing_spaces"], profile["distinct"], values))
    title = f"Columns: {name}"
    parts.append(section(title, table(
        title, ("Column", "Type seen", "Nulls", "Spaces", "Distinct", "Values"),
        column_rows, numeric=(2, 3, 4),
    ) + (f'<div class="value-charts">{"".join(value_charts)}</div>' if value_charts else "")))

null_counts = sorted(
    (
        (f"{name}.{column}", profile["nulls"])
        for name, t in T.items()
        for column, profile in t["column_profile"].items()
        if profile["nulls"] > 0
    ),
    key=lambda entry: (-entry[1], entry[0]),
)
parts.append(section("Nulls per column", chart(null_counts) if null_counts else "<p>No nulls found.</p>"))

example_columns = ("cst_id", "cst_firstname", "cst_lastname", "cst_marital_status", "cst_gndr", "cst_create_date")
parts.append(section("Duplicate customer IDs: example", table(
    "Duplicate customer ID examples", ("cst_id", "First name", "Last name", "Marital", "Gender", "Created"),
    (
        tuple(
            (MASKED if row[column] not in (None, "") else None)
            if column in MASKED_COLUMNS else row[column]
            for column in example_columns
        )
        for row in C["cust_duplicate_id_examples"]
    ),
)))

date_rows = []
for column in ("sls_order_dt", "sls_ship_dt", "sls_due_dt"):
    check = C[f"{column}_invalid"]
    date_rows.append((column, check["zero"], check["wrong_length"], check["unparseable_8_digit"],
                      check["invalid_total"], check["min"], check["max"]))
parts.append(section("Sales dates (integers yyyymmdd)", table(
    "Sales dates", ("Column", "Value 0", "Wrong length", "8 digits, not a date", "Invalid total", "Min", "Max"),
    date_rows, numeric=(1, 2, 3, 4),
), f"Orders after the ship date or due date: {C['order_after_ship_or_due']:,}."))

sales_causes = (
    ("Null sales", "sales_null"),
    ("Bad sales (zero or negative)", "sales_zero_or_negative"),
    ("Null price", "price_null"),
    ("Bad price (zero or negative)", "price_zero_or_negative"),
    ("Bad quantity (zero or negative)", "quantity_zero_or_negative"),
    ("Math wrong (complete rows)", "complete_rows_where_sales_not_equal_qty_x_price"),
)
sales_counts = [(label, SM[key]) for label, key in sales_causes]
sales_issue_total = SM["rows_with_any_sales_issue"]
sales_note = ""
if sum(count for _, count in sales_counts) > sales_issue_total:
    sales_note = '<p class="note">One row can have several causes, so the counts can overlap.</p>'
parts.append(section(
    "Sales = quantity x price",
    chart(sales_counts) + sales_note,
    f"Rows with any sales issue: {sales_issue_total:,}.",
))

parts.append(section("Birth dates", chart((
    ("Future", birthdate["future"]),
    ("Before 1924", birthdate["before_1924"]),
    ("Wrong format", birthdate["malformed"]),
)), f"Checked as of {birthdate['as_of']}."))

max_orphans = max((match["orphans"] for match in km.values()), default=0)
parts.append(section("Relationships and orphans", table(
    "Relationships and orphans", ("Key pair", "Rule", "Child rows", "Orphans", "Examples"),
    (
        (pair, match["rule"], match["child_rows"], bar(match["orphans"], max_orphans),
         ", ".join(map(str, list(dict.fromkeys(match["orphan_examples"]))[:3])))
        for pair, match in km.items()
    ),
    numeric=(2,), markup=(3,),
), "An orphan is a child row whose key has no parent."))

parts.append(section("Personal data",
    f"<p>Columns with personal data: {esc(', '.join(C['personal_data_columns']))}.</p>"
    "<p>Names and birth dates are masked.</p>"
))
parts.append(section("Input for the data contract and business questions", decisions(
    f for f in FINDINGS if "contract" in f[5] or "business" in f[5]
)))
parts.append(section("Input for the pipeline (silver rules)", decisions(
    f for f in FINDINGS if "pipeline" in f[5]
)))

CSS = """
:root {
  color-scheme: dark;
  --ground: #080513;
  --plate: linear-gradient(160deg, #1b1436, #110c24);
  --ink: #ece7f8;
  --muted: rgba(236, 231, 248, .72);
  --line: rgba(236, 231, 248, .14);
  --line-soft: rgba(236, 231, 248, .08);
  --plate-border: rgba(138, 99, 242, .28);
  --purple: #8a63f2;
  --purple-soft: #c9b8ff;
  --red: #ff8a73;
  --orange: #ffa657;
  --mono: ui-monospace, Consolas, monospace;
}
* { box-sizing: border-box; }
body {
  position: relative;
  margin: 0;
  background: var(--ground);
  color: var(--ink);
  font: 18px/1.5 system-ui, "Segoe UI", sans-serif;
}
body::before, body::after {
  content: "";
  pointer-events: none;
}
body::before {
  position: absolute;
  inset: 0 0 auto;
  height: min(1600px, 100%);
  background: radial-gradient(1500px 900px at 50% 420px, #161033, #0e0a1d 55%, transparent);
}
body::after {
  position: fixed;
  inset: 0;
  background-image: linear-gradient(rgba(173, 150, 255, .05) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(173, 150, 255, .05) 1px, transparent 1px);
  background-size: 46px 46px;
}
main {
  position: relative;
  z-index: 1;
  max-width: 1440px;
  margin: auto;
  padding: 64px clamp(16px, 4vw, 48px) 120px;
  overflow-wrap: anywhere;
}
h1, h2, h3, p, dl, dd { margin: 0; }
h1 { font-size: clamp(34px, 5vw, 56px); letter-spacing: -.02em; line-height: 1.05; }
.lead { margin-top: 16px; font-size: clamp(18px, 2.2vw, 25px); }
.kpis {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  margin-top: 40px;
  border-block: 1px solid var(--line);
}
.kpi { padding: 18px 12px; }
.kpi + .kpi { border-left: 1px solid var(--line); }
.kpi dt { color: var(--muted); }
.kpi dd { margin-top: 6px; font-size: clamp(22px, 3vw, 36px); font-weight: 700; line-height: 1.15; }
.s { margin-top: clamp(52px, 7.6vw, 104px); }
.s h2 { font-size: clamp(25px, 3vw, 32px); line-height: 1.15; letter-spacing: -.01em; }
.one { margin-top: 8px; font-size: 20px; font-weight: 600; }
.vis { margin-top: 24px; min-width: 0; }
.note, .vis > p + p { margin-top: 12px; }
.note, .muted { color: var(--muted); }
.table-scroll { width: 100%; max-width: 100%; overflow-x: auto; }
.table-scroll:focus-visible { outline: 2px solid var(--purple-soft); outline-offset: 2px; }
.t { width: 100%; border-collapse: collapse; font-size: 16px; }
.t th, .t td { padding: 12px 16px 12px 0; text-align: left; vertical-align: top; }
.t th:last-child, .t td:last-child { padding-right: 0; }
.t th { border-bottom: 1px solid var(--line); color: var(--muted); font-weight: 600; }
.t td { border-bottom: 1px solid var(--line-soft); }
.t td:first-child { color: var(--purple-soft); font-weight: 600; }
.t .num { text-align: right; white-space: nowrap; }
.num, .count, .bar-label, .tag { font-family: var(--mono); }
.tag {
  display: inline-block;
  padding: 2px 8px;
  border: 1px solid currentColor;
  border-radius: 8px;
  font-size: 14px;
  white-space: nowrap;
}
.critical { color: var(--red); }
.warning { color: var(--orange); }
.info { color: var(--purple-soft); }
.chart { display: grid; gap: 10px; max-width: 65rem; margin: 0; padding: 0; list-style: none; }
.bar-row { display: grid; grid-template-columns: minmax(0, 2fr) minmax(0, 3fr); gap: 16px; align-items: center; }
.bar-label { white-space: pre-wrap; }
.measure { display: grid; grid-template-columns: minmax(0, 1fr) max-content; gap: 10px; align-items: center; }
.count { min-width: 7ch; }
.t .measure { min-width: 9rem; }
.bar-fill { height: .8rem; border-radius: 2px; background: var(--purple); }
.value-charts {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 24rem), 1fr));
  gap: 16px;
  margin-top: 24px;
}
.value-chart, .copy { background: var(--plate); border: 1px solid var(--plate-border); border-radius: 14px; }
.value-chart { padding: 16px; }
.value-chart h3 { margin-bottom: 12px; color: var(--purple-soft); font: 600 16px/1.4 var(--mono); }
.value-chart .chart { font-size: 14px; }
.copy { margin: 0; padding: 20px 24px 20px 44px; }
.copy li + li { margin-top: 12px; }
@media (max-width: 600px) {
  .kpis { grid-template-columns: repeat(auto-fit, minmax(min(100%, 7rem), 1fr)); }
  .kpi + .kpi { border-left: 0; }
  .bar-row { gap: 8px; }
}
"""

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Data profile: CRM and ERP sources</title>
<style>{CSS}</style>
</head>
<body>
<main>
<h1>Data profile: CRM and ERP sources</h1>
<p class="lead">Source quality findings and checks before the bronze load.</p>
{"".join(parts)}
</main>
</body>
</html>
"""
OUT.write_text(page, encoding="utf-8")
print(f"wrote {OUT}")
