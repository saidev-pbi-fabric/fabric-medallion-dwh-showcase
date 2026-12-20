"""
00_codex_access_test_readonly.py
What:     One-minute test that the Azure sign-in and the read-only model query work from the
          shell that runs it (used to test Codex before the snapshot refresh). Prints no token.
Needs:    Azure CLI signed in; Python 3 standard library; 01_app_data_checks_readonly.py in this folder.
Run:      python scripts/09_app/00_codex_access_test_readonly.py
Expected: "ACCESS TEST PASS: token length N, Customer rows R" and exit code 0.
"""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("chk1", HERE / "01_app_data_checks_readonly.py")
chk1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chk1)

tok = chk1.token()
rows = chk1.run('EVALUATE ROW("n", COUNTROWS(Customer))', tok)
value = list(rows[0].values())[0]
print(f"ACCESS TEST PASS: token length {len(tok)}, Customer rows {value}")
