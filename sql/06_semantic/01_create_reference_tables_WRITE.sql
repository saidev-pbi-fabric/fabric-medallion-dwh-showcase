/* ============================================================================
   01_create_reference_tables_WRITE.sql
   What:     Two small static lookup tables in the gold schema for the semantic
             model. They have no relationship to the fact table. DAX measures
             use them to group sales by age band (age at order date) and by
             basket type (what an order holds). Static reference data, so the
             gold load procedure does not touch them.
   Needs:    Write access to warehouse wh_dwh_medallion. Gold schema exists.
   Run:      Fabric SQL editor, whole file once. Safe to re-run (drops first).
   Expected: gold.ref_age_band 6 rows, gold.ref_basket_type 3 rows.
   Real project note: a real project would compute age band and basket type
   as columns in gold. We keep the Phase 1 gold load unchanged and do the
   grouping in DAX; moving it into gold is listed for Phase 2.
   ============================================================================ */

DROP TABLE IF EXISTS gold.ref_age_band;
CREATE TABLE gold.ref_age_band
(
    age_band       varchar(20) NOT NULL,
    age_band_order int         NOT NULL,
    min_age        int         NULL,   -- inclusive; NULL for Unknown
    max_age        int         NULL    -- inclusive; NULL for Unknown
);

INSERT INTO gold.ref_age_band (age_band, age_band_order, min_age, max_age) VALUES
    ('Under 35',    1,   0,  34),
    ('35 to 44',    2,  35,  44),
    ('45 to 54',    3,  45,  54),
    ('55 to 64',    4,  55,  64),
    ('65 and over', 5,  65, 120),
    ('Unknown',     6, NULL, NULL);

DROP TABLE IF EXISTS gold.ref_basket_type;
CREATE TABLE gold.ref_basket_type
(
    basket_type       varchar(20) NOT NULL,
    basket_type_order int         NOT NULL,
    has_bike          bit         NOT NULL,
    has_addon         bit         NOT NULL
);

INSERT INTO gold.ref_basket_type (basket_type, basket_type_order, has_bike, has_addon) VALUES
    ('Bike only',     1, 1, 0),
    ('Bike + add-on', 2, 1, 1),
    ('Add-on only',   3, 0, 1);

SELECT 'ref_age_band' AS table_name, COUNT(*) AS row_count FROM gold.ref_age_band
UNION ALL
SELECT 'ref_basket_type', COUNT(*) FROM gold.ref_basket_type;
