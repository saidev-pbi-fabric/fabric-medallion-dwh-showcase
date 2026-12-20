# Proof: live read spike (2026-12-20)

Files: run1.png (first run table), run2.png (after "Run again"), signed-out.png (visitor with no sign-in).
Made by scripts/09_app/05_live_spike_run_readonly.mjs and 06_live_spike_signed_out_readonly.mjs. Pictures are from the third test run (9.5 s first run, 2.5 s re-run). The script now exits non-zero unless both runs show 3 PASS: it did exit 0.

Quoted output, second test run:
- `Q1 New buyers in 2013  12521  12521  PASS  954.1 ms`
- `Q2 Touring orders with helmets  41.1% (885 of 2154)  41.1% (885 of 2154)  PASS  321.3 ms`
- `Q3 Returned within 90 days  11.0% (826 of 7500)  11.0% (826 of 7500)  PASS  1234.4 ms`
- `Total: 2510.1 ms`, then after "Run again" `Total: 1957.9 ms`

First test run (new browser session): `Total: 9863.6 ms`, Q1 8287.3 ms, Q2 375.3 ms, Q3 1200.7 ms. Cold load to result: 20.4 s (first test), 16.6 s (second).
Direct REST, same DAX: Q1 1.46 s, Q2 0.30 s, Q3 1.57 s (`{'[AddonOnlyBuyers]': 8844, '[Eligible90]': 7500, '[Back90]': 826}`).
Signed-out text: "Sign in to continue. This app is private. Sign in with your Microsoft Fabric account to open it."
Deploy result: `components: runtime success, data disabled, connectors success, staticHosting success`; connector generate step `skipped, non-graphql-connector`.
No customer rows appear in any picture.
