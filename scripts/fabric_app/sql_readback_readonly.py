"""What: read-only SQL query against the app's SQL database in Fabric, using an Azure CLI token.
Prerequisites: az login, pyodbc, ODBC Driver 17. Env: SQL_SERVER (host,port), SQL_DB, optional SQL_QUERY.
Run: python scripts/fabric_app/sql_readback_readonly.py
Expected: column header line then one tab-separated line per row.
Use a read-only database identity. The query check is not a security boundary."""
import os, re, struct, subprocess, sys
import pyodbc
q = os.environ.get("SQL_QUERY", "SELECT s.name+'.'+t.name AS tbl FROM sys.tables t JOIN sys.schemas s ON s.schema_id=t.schema_id")
if (not re.match(r"^\s*SELECT\b", q, re.IGNORECASE)
        or re.search(r";|--|/\*|\*/", q)
        or len(re.findall(r"\bSELECT\b", q, re.IGNORECASE)) != 1
        or re.search(r"\b(INTO|INSERT|UPDATE|DELETE|MERGE|DROP|ALTER|CREATE|EXEC|EXECUTE|TRUNCATE|GRANT|REVOKE|DENY|DBCC|USE|BACKUP|RESTORE|WAITFOR|DECLARE|SET|PRINT|THROW|RAISERROR|BEGIN|END|IF|WHILE|RETURN)\b", q, re.IGNORECASE)):
    sys.exit("Only SELECT is allowed")
tok = subprocess.run("az account get-access-token --resource https://database.windows.net/ --query accessToken -o tsv", shell=True, capture_output=True, text=True).stdout.strip().encode("utf-16-le")
blob = struct.pack(f"<I{len(tok)}s", len(tok), tok)
cn = pyodbc.connect(f"DRIVER={{ODBC Driver 17 for SQL Server}};SERVER={os.environ['SQL_SERVER']};DATABASE={os.environ['SQL_DB']};Encrypt=yes", attrs_before={1256: blob})
cur = cn.cursor(); cur.execute(q)
print("\t".join(c[0] for c in cur.description))
for r in cur.fetchall(): print("\t".join("" if v is None else str(v) for v in r))
