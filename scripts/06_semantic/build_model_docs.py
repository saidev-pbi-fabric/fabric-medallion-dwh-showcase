"""
build_model_docs.py
What:     Builds the semantic model documentation in docs/semantic/model-docs/
          (data-dictionary.md and measures.md) straight from the TMDL files in
          fabric/sm_dwh_sales.SemanticModel, so every type, description and
          DAX expression in the docs is the one in the model. The plain-language
          explanations of each measure live in EXPLAIN below and are reviewed
          by hand. Structure follows the document-powerbi-semantic-model skill
          templates.
Needs:    Python 3 standard library.
Run:      python scripts/06_semantic/build_model_docs.py
Expected: "data-dictionary.md: N tables, M columns" and "measures.md: K measures".
          Fails if a measure in the model has no explanation, or an
          explanation names a measure that is not in the model.
"""
import pathlib
import re
import sys

SRC = pathlib.Path("fabric/sm_dwh_sales.SemanticModel/definition")
OUT = pathlib.Path("docs/semantic/model-docs")
TABLE_ORDER = ["Sales", "Customer", "Product", "Date", "Age Band", "Basket Type", "Buyer Rank"]

ROLE = {
    "Sales": ("Fact", "one row per sales order line (60,398 rows)"),
    "Customer": ("Dimension", "one row per customer, plus the Unknown row (key -1)"),
    "Product": ("Dimension", "one row per current product, plus the Unknown row (key -1)"),
    "Date": ("Dimension (marked date table)", "one row per calendar day, 2010-01-01 to 2014-12-31"),
    "Age Band": ("Lookup (no relationship)", "one row per age band (6 rows)"),
    "Basket Type": ("Lookup (no relationship)", "one row per basket type (3 rows)"),
    "Buyer Rank": ("Chart axis (no relationship)", "one row per whole percentage from 0 to 100"),
}

# Plain-language purpose, then mechanics notes. Keys must match measure names exactly.
EXPLAIN = {
    "Sales": ("Total sales amount of the lines in the current selection.",
              ["Sums `Sales[sales_amount]`. On every line the amount equals quantity times price (checked in gold: 0 lines differ).",
               "Returns blank, not 0, when no line is in the selection.",
               "Amounts have no currency in the source."]),
    "Orders": ("Number of distinct orders in the current selection.",
               ["Distinct count of `Sales[order_number]`.",
                "Not additive: an order with a bike and a helmet counts once under Bikes and once under Accessories, but once in the total."]),
    "Sales Lines": ("Number of sales order lines in the current selection.",
                    ["Counts rows of Sales. Additive across any grouping."]),
    "Buyers": ("Number of distinct customers who bought in the current selection.",
               ["Distinct count of `Sales[customer_key]`. Not additive across groups or periods."]),
    "Units": ("Number of units sold.",
              ["Sums `Sales[quantity]`. Named Units because the service rejects a measure with the same name as the column `quantity`."]),
    "Products Sold": ("Number of distinct products that sold in the current selection.",
                      ["Distinct count of `Sales[product_key]`."]),
    "Sales per Order": ("Average sales amount per order (average order value).",
                        ["Depends on [Sales] and [Orders]. DIVIDE returns blank when there are no orders.",
                         "Falls from 3,193 (2011) to 768 (2013) because of cheaper bike models and small add-on orders, not because prices fell."]),
    "Sales per Buyer": ("Average sales amount per buyer in the current selection.",
                        ["Depends on [Sales] and [Buyers]. Blank when there are no buyers."]),
    "Lines per Order": ("Average number of lines per order.",
                        ["Depends on [Sales Lines] and [Orders]."]),
    "Sales Share": ("Share of sales of the current product or customer group against all products and customers, inside the same dates. Basket and age band filters do not change it.",
                    ["REMOVEFILTERS on Product and Customer clears those filters for the denominator only. Date filters stay, so the share is within the selected period.",
                     "Lookup tables (Age Band, Basket Type) have no relationship, so they do not change this measure."]),
    "Sales Prior Year": ("Sales on the selected dates shifted one year back.",
                         ["Shifts each selected day, preserves gaps and maps a full February to a full February. Replaces the current Date filters with the shifted dates.",
                          "Can show partial prior-year sales, such as the three dated sales days in 2010 when 2011 is selected."]),
    "Sales YoY %": ("Sales change relative to the prior-year period.",
                    ["Both periods must be within the global range from first to last dated sale. An undated selection, a blank current value or an absent or zero prior value returns blank.",
                     "Full calendar years 2010, 2011 and 2014 return blank for YoY on this dataset."]),
    "Orders Prior Year": ("Distinct orders on the selected dates shifted one year back.",
                          ["Uses the same date shift as [Sales Prior Year]."]),
    "Orders YoY %": ("Change in distinct orders relative to the prior-year period.",
                     ["Uses the same coverage and blank rules as [Sales YoY %]."]),
    "Buyers Prior Year": ("Number of distinct buyers on the selected dates shifted one year back.",
                          ["Shifts each selected date, preserves gaps and maps a full February to a full February. Replaces only the Date filters.",
                           "Returns blank if either period falls outside global dated sales coverage, the selection includes undated sales, or either period has no buyers in the current slice."]),
    "Sales per Order Prior Year": ("Average sales per order on the selected dates shifted one year back.",
                                   ["Divides [Sales Prior Year] by [Orders Prior Year]. Both use the same date shift and keep the other filters.",
                                    "Returns blank if either period falls outside global dated sales coverage, the selection includes undated sales, current sales per order is blank, or the prior period has no orders."]),
    "Repeat Buyers": ("Number of buyers in the current selection who placed 2 or more orders over their full history.",
                      ["Takes the buyers in the current selection, then counts each buyer's orders with REMOVEFILTERS on Date, Product and Customer. The buyer itself stays filtered through context transition on `Sales[customer_key]`.",
                       "So a buyer who bought once in 2012 and once in 2013 is a repeat buyer in both years.",
                       "All dates: 6,865 (tested)."]),
    "One-Order Buyers": ("Number of buyers in the current selection with exactly one order over their full history.",
                         ["[Buyers] minus [Repeat Buyers]. All dates: 11,619 (tested)."]),
    "Repeat Buyer Sales": ("Sales in the current selection that come from repeat buyers.",
                           ["Uses the same repeat-buyer list as [Repeat Buyers] as a filter on [Sales]. The current selection still applies to the sales."]),
    "Repeat Buyer Sales %": ("Share of sales that comes from repeat buyers.",
                             ["Depends on [Repeat Buyer Sales] and [Sales]. All dates: 77.0% (tested)."]),
    "New Buyers": ("Buyers with activity in the current selection whose first dated order falls within the selected dates.",
                   ["For each buyer in the selection, finds the first order date over the full history (REMOVEFILTERS on Date, Product and Customer), then keeps buyers whose first order date is in the set of selected dates (CONTAINS), so a selection with gaps (January and March) works.",
                    "Uses order dates, not the CRM create date, because the create dates fall after all sales.",
                    "2 buyers have only undated lines, so they are never new buyers. 2013: 12,521; January plus March 2013: 1,489 (both tested)."]),
    "Add-on Buyers": ("Buyers in the selection with a dated Accessories or Clothing purchase over their full history.",
                      ["The current filters define the visible buyers. The first add-on date uses all their dated orders."]),
    "Add-on Buyers Returned": ("Add-on buyers with later dated order activity.",
                               ["A buyer counts if their last order date is strictly later than their first add-on purchase date. Same-day activity is excluded."]),
    "Add-on Return Rate": ("Share of add-on buyers with later dated order activity.",
                           ["Returns zero for a populated cohort with no returns and blank for an empty cohort.",
                            "Follow-up varies with the date of the first qualifying purchase. Use a common follow-up window to compare cohorts."]),
    "Top 20% Buyers Sales %": ("Sales share of the top 20% of buyers in the current selection.",
                               ["Rounds the buyer count down, with a minimum of one when buyers are present. Ranks by sales descending, then customer key ascending."]),
    "Top 10 Buyers Sales %": ("Sales share of up to 10 buyers in the current selection.",
                              ["Ranks by sales descending, then customer key ascending."]),
    "Cumulative Sales Share by Buyer Rank": ("Share of selected sales from the top buyers through the selected rank percent.",
                                             ["Use `Buyer Rank[Buyer Rank Percent]` as the line chart X-axis and this measure as Y. The axis table is disconnected. Date, Product and Customer filters define the buyers and their sales.",
                                              "Ranks by sales descending, then customer key ascending. Positive percentiles round down to a whole buyer with a minimum of one. The 20% point matches [Top 20% Buyers Sales %].",
                                              "Returns 0% at rank 0% and 100% at rank 100%. Returns blank without one rank percent, any buyers, or nonzero sales."]),
    "Basket Orders": ("Number of orders whose basket type is among the Basket Type rows in the current filter.",
                      ["Use it with `Basket Type[Basket Type]` on an axis, legend or slicer. Several types can be selected; with no basket filter it returns all orders.",
                       "For each order it checks all its lines, over all dates and products, for a bike and for any non-bike line, then keeps orders whose pair of flags is in the selected types (CONTAINS).",
                       "2013: Bike only 1,205; Bike + add-on 8,501; Add-on only 11,581; Bike only plus Bike + add-on 9,706 (all tested)."]),
    "Basket Sales": ("Sales of orders whose basket type is among the selected Basket Type rows.",
                     ["Uses the same order flags as [Basket Orders]. With no basket filter, returns [Sales]. Sales count only the lines inside the current selection, so each line counts in its own year and year totals match [Sales]."]),
    "Basket Sales per Order": ("Average sales per order for the selected basket types.",
                               ["Depends on [Basket Sales] and [Basket Orders]. 2013 add-on-only orders average about 51."]),
    "Age Band Sales": ("Sales of lines whose age band is among the Age Band rows in the current filter, using the customer's age on the order date.",
                       ["Use it with `Age Band[Age Band]` on an axis or slicer. Several bands can be selected; with no band filter it returns all sales.",
                        "Iterates the sales lines, computes age in whole years from the birth date to the order date, and keeps a line if a selected band holds that age.",
                        "Feb 29 birthdays age up on Feb 28 in non-leap years. Missing dates and ages outside 0 to 120 go to Unknown."]),
    "Age Band Buyers": ("Number of distinct buyers with at least one line in the selected age bands.",
                        ["Uses the same line filter as [Age Band Sales]. With no band filter, returns [Buyers]. A buyer whose orders span two bands counts in each band, so bands do not add up to [Buyers]; a multi-band selection counts each buyer once."]),
}


def parse_tables():
    tables = {}
    for path in SRC.joinpath("tables").glob("*.tmdl"):
        lines = path.read_text(encoding="utf-8").split("\n")
        desc_buf, table, obj = [], None, None
        i = 0
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()
            if stripped.startswith("///"):
                desc_buf.append(stripped[3:].strip())
            elif line.startswith("table "):
                name = line[6:].strip().strip("'")
                table = {"name": name, "desc": " ".join(desc_buf), "columns": [], "measures": [],
                         "hierarchies": [], "storage": ""}
                tables[name] = table
                desc_buf = []
            elif line.startswith("\tcolumn "):
                obj = {"name": line[8:].strip().strip("'"), "desc": " ".join(desc_buf), "hidden": False,
                       "type": "", "source": "", "sortBy": "", "format": ""}
                table["columns"].append(obj)
                desc_buf = []
            elif line.startswith("\thierarchy "):
                obj = {"name": line[11:].strip().strip("'"), "levels": []}
                table["hierarchies"].append(obj)
                desc_buf = []
            elif line.startswith("\t\tlevel ") and obj is not None and "levels" in obj:
                obj["levels"].append(line[8:].strip().strip("'"))
            elif line.startswith("\tmeasure "):
                head = line[9:]
                name, _, expr = head.partition("=")
                expr_lines = [expr.strip()] if expr.strip() else []
                j = i + 1
                while j < len(lines) and (lines[j].startswith("\t\t\t") or lines[j].strip() == ""):
                    if lines[j].startswith("\t\t\t"):
                        expr_lines.append(lines[j][3:])
                    j += 1
                obj = {"name": name.strip().strip("'"), "desc": " ".join(desc_buf),
                       "expr": "\n".join(expr_lines).rstrip(), "format": "", "folder": ""}
                table["measures"].append(obj)
                desc_buf = []
                i = j
                continue
            elif line.startswith("\tpartition "):
                obj = None
            elif line.startswith("\t\tmode: "):
                mode = stripped.partition(":")[2].strip()
                table["storage"] = {"directLake": "Direct Lake", "import": "Import"}.get(mode, mode)
            elif line.startswith("\t\t") and obj is not None and "levels" not in obj:
                key, _, val = stripped.partition(":")
                val = val.strip()
                if stripped == "isHidden":
                    obj["hidden"] = True
                elif key == "dataType":
                    obj["type"] = val
                elif key == "sourceColumn":
                    obj["source"] = val
                elif key == "sortByColumn":
                    obj["sortBy"] = val.strip("'")
                elif key == "formatString":
                    obj["format"] = val
                elif key == "displayFolder":
                    obj["folder"] = val
            i += 1
    return tables


def md_escape(text):
    return text.replace("|", "\\|")


def build():
    tables = parse_tables()
    OUT.mkdir(parents=True, exist_ok=True)

    # ---- data dictionary ----
    out = ["# Data Dictionary: sm_dwh_sales", "",
           "One section per table, built from the model files (TMDL). Descriptions are the model's own descriptions, "
           "the same text Copilot and data agents read. The Buyer Rank axis is a standalone calculated table.", ""]
    ncols = 0
    for t in TABLE_ORDER:
        tb = tables[t]
        role, grain = ROLE[t]
        out += [f"## {t}", "", f"**Role:** {role} &nbsp;·&nbsp; **Grain:** {grain} &nbsp;·&nbsp; **Storage:** {tb['storage']}", "",
                tb["desc"], "",
                "| Column | Type | Hidden? | Source column | Sort by | Description |",
                "|---|---|---|---|---|---|"]
        for c in tb["columns"]:
            ncols += 1
            out.append(f"| {c['name']} | {c['type']} | {'Yes' if c['hidden'] else 'No'} | {c['source']} | "
                       f"{c['sortBy'] or '-'} | {md_escape(c['desc']) or '(none: hidden technical column)'} |")
        out.append("")
    out += ["## Notes on this dictionary", "",
            "- Hidden columns are keys, sort helpers, band limits and fields kept out of use on purpose (Cost, Create Date). Hidden columns are guidance only, not security.",
            "- The Source column shows the gold column name or, for Buyer Rank, the calculated source column.",
            "- Gaps and open points are in [open-questions.md](./open-questions.md).", ""]
    (OUT / "data-dictionary.md").write_text("\n".join(out), encoding="utf-8")
    print(f"data-dictionary.md: {len(TABLE_ORDER)} tables, {ncols} columns")

    # ---- measures ----
    measures = tables["Sales"]["measures"]
    names = {m["name"] for m in measures}
    missing = names - EXPLAIN.keys()
    extra = EXPLAIN.keys() - names
    if missing or extra:
        sys.exit(f"explanations out of step: missing {sorted(missing)}, extra {sorted(extra)}")
    out = ["# Measures: sm_dwh_sales", "",
           "Grouped by the model's display folders. Every measure lives on the Sales table. Each entry gives the purpose first, "
           "then how it works, then the exact DAX from the model. \"Tested\" means the value matched a SQL query on the warehouse "
           "(tests/06_semantic/test_measures_readonly.py, 28 checks).", ""]
    folders = []
    for m in measures:
        if m["folder"] not in folders:
            folders.append(m["folder"])
    out += ["## Contents", ""]
    for f in folders:
        out.append(f"- {f}: " + ", ".join(m["name"] for m in measures if m["folder"] == f))
    out.append("")
    for f in folders:
        out += [f"## {f}", ""]
        for m in [m for m in measures if m["folder"] == f]:
            purpose, notes = EXPLAIN[m["name"]]
            out += [f"### {m['name']}", "", purpose, ""]
            out += [f"- {n}" for n in notes]
            out += [f"- Format: `{m['format']}`", f"- Model description: {m['desc']}", "",
                    "```dax", f"{m['name']} =", m["expr"], "```", ""]
    out += ["## Measures with unclear purpose", "",
            "None. Every measure maps to a question in docs/semantic/business_problem.md.", ""]
    (OUT / "measures.md").write_text("\n".join(out), encoding="utf-8")
    print(f"measures.md: {len(measures)} measures")


if __name__ == "__main__":
    build()
