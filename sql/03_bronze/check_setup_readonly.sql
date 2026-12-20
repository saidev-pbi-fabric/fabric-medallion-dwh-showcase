/*
What it does:  Read-only check of the Step 3 setup. Lists every table in the bronze and audit
               schemas, and how many columns and rows each has. Changes nothing.
Prerequisites: None. Run any time.
How to run:    Warehouse editor > New SQL query > paste > Run.
Expected after Step B:   2 audit tables with 0 rows: bronze_load_log (8 columns), dq_results (7 columns),
                         plus load_config (14 columns, 6 rows).
Expected after Step C:   6 more tables in schema bronze, all with 0 rows.
Compare the result with the list above and tell Claude "match" or paste the result.
*/

SELECT
    s.name AS schema_name,
    t.name AS table_name,
    (SELECT COUNT(*) FROM sys.columns c WHERE c.object_id = t.object_id) AS column_count
FROM sys.tables t
JOIN sys.schemas s ON s.schema_id = t.schema_id
WHERE s.name IN ('bronze', 'audit')
ORDER BY s.name, t.name;
