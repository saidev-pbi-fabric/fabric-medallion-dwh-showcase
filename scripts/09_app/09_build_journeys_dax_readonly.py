"""
09_build_journeys_dax_readonly.py
What:     Writes q4_journeys.dax (full journeys table as one DAX query, aggregates only) and one file per kind.
Run:      python scripts/09_app/09_build_journeys_dax_readonly.py   Expected: q4_journeys.dax, q4_basket.dax, q4_bike.dax, q4_pair.dax in the current folder.
"""
W = (30, 60, 90, 180)
flags = ",\n".join(
    f'        "@e{w}", IF ( DataEnd - [@First] >= {w}, 1, 0 ),\n        "@b{w}", IF ( DataEnd - [@First] >= {w} && NOT ISBLANK ( [@Gap] ) && [@Gap] <= {w}, 1, 0 )' for w in W)
base_cols = ['fy', 'co', 'later', 'lbike'] + [f'e{w}' for w in W] + [f'b{w}' for w in W]
def sel(kind_expr, k1, k2):
    return ("SELECTCOLUMNS ( {src}, \"fy\", YEAR ( [@First] ), \"co\", [@Country], \"kind\", \"" + kind_expr + "\", \"k1\", " + k1 + ", \"k2\", " + k2 +
            ", \"later\", [@LaterN], \"lbike\", [@LbN]" + "".join(f', "e{w}", [@e{w}], "b{w}", [@b{w}]' for w in W) + " )")
agg = lambda t: ("GROUPBY ( " + t + ", [fy], [co], [kind], [k1], [k2], \"buyers\", COUNTX ( CURRENTGROUP (), 1 ), \"came_back\", SUMX ( CURRENTGROUP (), [later] ), \"later_bike\", SUMX ( CURRENTGROUP (), [lbike] )"
                 + "".join(f', "eligible{w}", SUMX ( CURRENTGROUP (), [e{w}] ), "back{w}", SUMX ( CURRENTGROUP (), [b{w}] )' for w in W) + " )")
cust = f'''VAR DataEnd = DATE ( 2014, 1, 28 )
VAR Cust =
    ADDCOLUMNS (
        FILTER (
            ADDCOLUMNS (
                VALUES ( Sales[customer_key] ),
                "@First", CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ) )
            ),
            NOT ISBLANK ( [@First] )
        ),
        "@Country", LOOKUPVALUE ( Customer[Country], Customer[customer_key], Sales[customer_key] ),
        "@HasBike", VAR f = [@First] RETURN CALCULATE ( NOT ISEMPTY ( Sales ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Sales[order_date] = f, Product[Category] = "Bikes" ),
        "@HasAddon", VAR f = [@First] RETURN CALCULATE ( NOT ISEMPTY ( Sales ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Sales[order_date] = f, Product[Category] <> "Bikes" ),
        "@LaterN", VAR f = [@First] RETURN IF ( CALCULATE ( NOT ISEMPTY ( Sales ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Sales[order_date] > f ), 1, 0 ),
        "@LbN", VAR f = [@First] RETURN IF ( CALCULATE ( NOT ISEMPTY ( Sales ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Sales[order_date] > f, Product[Category] = "Bikes" ), 1, 0 ),
        "@Gap", VAR f = [@First] VAR m = CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Sales[order_date] > f ) RETURN IF ( ISBLANK ( m ), BLANK (), m - f )
    )
VAR CustW =
    ADDCOLUMNS (
        Cust,
{flags}
    )
'''
B = """SELECTCOLUMNS ( CALCULATETABLE ( SUMMARIZE ( Sales, Product[Subcategory] ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Customer ), Sales[customer_key] = c, Sales[order_date] = f, Product[Category] = "Bikes" ), "@bike", Product[Subcategory] )"""
A = """SELECTCOLUMNS ( CALCULATETABLE ( SUMMARIZE ( Sales, Product[Subcategory] ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Customer ), Sales[customer_key] = c, Sales[order_date] = f, Product[Category] <> "Bikes" ), "@addon", Product[Subcategory] )"""
basket = "SELECTCOLUMNS ( CustW, " + '"fy", YEAR ( [@First] ), "co", [@Country], "kind", "basket", "k1", IF ( [@HasBike] && [@HasAddon], "Bike + add-on", IF ( [@HasBike], "Bike only", "Add-on only" ) ), "k2", ""' + ", \"later\", [@LaterN], \"lbike\", [@LbN]" + "".join(f', "e{w}", [@e{w}], "b{w}", [@b{w}]' for w in W) + " )"
tail = ", \"later\", [@LaterN], \"lbike\", [@LbN]" + "".join(f', "e{w}", [@e{w}], "b{w}", [@b{w}]' for w in W) + " )"
bike = f"""SELECTCOLUMNS ( GENERATE ( CustW, VAR f = [@First] VAR c = Sales[customer_key] RETURN {B} ), "fy", YEAR ( [@First] ), "co", [@Country], "kind", "bike", "k1", [@bike], "k2", ""{tail}"""
pair = f"""SELECTCOLUMNS ( GENERATE ( CustW, VAR f = [@First] VAR c = Sales[customer_key] VAR B = {B} VAR A = {A} RETURN CROSSJOIN ( B, A ) ), "fy", YEAR ( [@First] ), "co", [@Country], "kind", "pair", "k1", [@bike], "k2", [@addon]{tail}"""
q = "EVALUATE\n" + cust + "RETURN\nUNION (\n" + ",\n".join(agg(t) for t in (basket, bike, pair)) + "\n)\n"
open("q4_journeys.dax", "w", encoding="utf-8").write(q)

for name, t in (("basket", basket), ("bike", bike), ("pair", pair)):
    open(f"q4_{name}.dax", "w", encoding="utf-8").write("EVALUATE\n" + cust + "RETURN\n" + agg(t) + "\n")
