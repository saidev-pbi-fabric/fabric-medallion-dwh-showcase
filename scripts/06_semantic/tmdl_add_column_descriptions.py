"""
tmdl_add_column_descriptions.py
What:     Adds a "///" description above each visible column listed below in
          the sm_dwh_sales TMDL, if the column has none yet. Descriptions are
          what Copilot and data agents read first (about 200 characters).
Needs:    Python 3 standard library.
Run:      python scripts/06_semantic/tmdl_add_column_descriptions.py
Expected: prints one line per description added. Safe to re-run.
"""
import pathlib

TABLES = pathlib.Path("fabric/sm_dwh_sales.SemanticModel/definition/tables")

DESCRIPTIONS = {
    "Customer.tmdl": {
        "'Customer Number'": "Customer business number from CRM, for example AW00011000. Use to identify one customer.",
        "'First Name'": "Customer first name from CRM.",
        "'Last Name'": "Customer last name from CRM.",
        "'Marital Status'": "Married or Single, from CRM.",
        "Gender": "Female, Male or n/a. CRM value first, ERP value when CRM has none.",
        "'Birth Date'": "Customer birth date from ERP. Use the Age Band table and measures for age at the order date.",
    },
    "Product.tmdl": {
        "'Product Number'": "Product business number, for example BK-M68B-42.",
        "'Product Name'": "Product name including model, colour and size, for example Mountain-200 Black- 46.",
        "Subcategory": "Product subcategory, for example Road Bikes, Helmets or Jerseys.",
        "'Product Line'": "Road, Mountain, Touring or Other Sales. Other Sales holds most accessories and clothing.",
    },
    "Date.tmdl": {
        "Date": "Calendar day. Sales join here on the order date. Use this table for every time question.",
        "Year": "Calendar year of the order date. 2011, 2012 and 2013 are full years; 2010 and 2014 are partial.",
        "Quarter": "Calendar quarter number, 1 to 4.",
        "'Month Name'": "Month name, sorted by month number.",
        "'Week Day'": "Day of the week name, sorted Monday to Sunday by the gold week day number.",
    },
    "Age Band.tmdl": {
        "'Age Band'": "Customer age band at the order date: Under 35, 35 to 44, 45 to 54, 55 to 64, 65 and over, Unknown.",
    },
    "Basket Type.tmdl": {
        "'Basket Type'": "What an order holds: Bike only, Bike + add-on, or Add-on only (accessories or clothing only).",
    },
}

for file_name, cols in DESCRIPTIONS.items():
    path = TABLES / file_name
    lines = path.read_text(encoding="utf-8").split("\n")
    out = []
    for i, line in enumerate(lines):
        for name, text in cols.items():
            if line == f"\tcolumn {name}" and not (out and out[-1].lstrip().startswith("///")):
                out.append(f"\t/// {text}")
                print(f"added {file_name} {name}")
        out.append(line)
    path.write_text("\n".join(out), encoding="utf-8")
