# Plan: two-layer design review output (Saidev yes 2026-12-15, "Yes, change it")

Why: the first review was too long to read ("too much cognitive load"). Reader gets one screen; the builder agent gets the detail.

## Step 1: Change the skill
Codex 6.2 Sol edits a staging copy of `powerbi-design-review`.
Done when:
- The procedure starts with "What must this report answer, and for whom?" from the requirements; if missing, the reviewer writes its assumed questions and lists them under Ask the business.
- Output layer 1 is one HTML page: per page screenshot with red numbered boxes on problem visuals (box position from PBIR visual position scaled to the screenshot canvas), then the top 3 fixes, one line each, plain words. Cohere light theme. Fits one screen at 1366 px wide with no sideways scroll.
- Output layer 2 is the full detail Markdown file for the builder agent, same content rules as before.
- Validator 0 errors.

## Step 2: Rerun on Sales Review
Done when:
- Both layers exist for Sales Review; layer 1 has at most 3 fixes and each box number matches a fix.

## Step 3: Check the HTML page in Edge
Done when:
- Codex Terra, running Edge itself, screenshots the page at 1366 px: no sideways scroll, boxes sit on the named visuals.
- The page opens in Edge for Saidev.
