/*
What:          Creates the 4 schemas of the medallion Warehouse: bronze, silver, gold, audit.
               Replaces the course script init_database.sql. Fabric creates the database itself
               (the Warehouse item), so there is no CREATE DATABASE here.
Prerequisites: Warehouse wh_dwh_medallion exists in the workspace.
How to run:    Run in the Warehouse SQL editor, or through the SQL endpoint by Claude Code.
               Safe to run again: each schema is created only if it does not exist.
Expected:      SELECT at the end returns 4 rows: audit, bronze, gold, silver.
*/

IF SCHEMA_ID('bronze') IS NULL EXEC('CREATE SCHEMA bronze');
IF SCHEMA_ID('silver') IS NULL EXEC('CREATE SCHEMA silver');
IF SCHEMA_ID('gold')   IS NULL EXEC('CREATE SCHEMA gold');
IF SCHEMA_ID('audit')  IS NULL EXEC('CREATE SCHEMA audit');

SELECT name FROM sys.schemas
WHERE name IN ('bronze', 'silver', 'gold', 'audit')
ORDER BY name;
