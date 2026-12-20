# Scripted first-time walk-through (deployed app)
Run by script, signed in, no database rows written. Names on screen are replaced by "signed-in user".

### 1. First visit (signed in already)
Page text in first 3 s: Microsoft Fabric Sign in to continue This app is private. Sign in with your Microsoft Fabric account to open it. Sign in

### 1b. Sign-in screen
Shown: Microsoft Fabric Sign in to continue This app is private. Sign in with your Microsoft Fabric account to open it. Sign in

### 2. Time to usable screen
8293 ms from navigation until the Pin button exists. Skeleton text seen first: "(not found)"

### 2b. Decisions button before opening
Decisions (3)

### 3. Open Decisions drawer
Header: Decisions Demo persona: Mira Cole · Category Manager Close | Footer: Saved to Fabric. | First 300 chars of content: Proposed (0) None yet Approved (3) TEST R1-1316 Offer a helmet to Touring buyers Expected result: More Touring buyers return within 90 days Touring Bikes + Helmets · 2013 · All countries · 885 of 2154 orders (41.1%) · 304 first-time buyers · 0 of 267 eligible returned within 90 days (0.0%) · Data th

### 3b. Column headings
Proposed (0) | Approved (3) | Rejected (0)

### 3c. Escape closes the drawer
Drawer open after Escape: false

### 4. Analyst role, Pin button
disabled=true | reason text: "Only the Category Manager can propose."

### 4b. Sales Lead role, Pin button
disabled=true | reason text: "Only the Category Manager can propose."

### 5. Pin form opened
Form text: Pin as proposal Touring Bikes + Helmets · 2013 · All countries · 885 of 2154 orders (41.1%) · 304 first-time buyers · 0 of 267 eligible returned within 90 days (0.0%) · Data through 2014-01-28 Action Expected result One line per field, up to 160 characters. Saved to the app's Fabric database. Everyone signed in to this app can see it. Saved entries cannot be edited or deleted. Check your text first. Add a comment to explain a correction. Cancel Save proposal

### 5b. Save with empty fields
Editor still open: true | browser validation message: "Please fill out this field."

### 5c. Type 200 characters
Field kept 160 characters (limit shown: 160)

### 5d. Save while offline (nothing is written)
Editor open: true | message: "Network error: Failed to fetch" | typed text kept: 30 chars

### 6. Cards in the drawer
3 proposal cards. History tab shows 0 (see next step)

### 6b. History tab
9 entries. First entry: Commented · TEST R3-1332 Offer a helmet to Touring buyers TEST R3-1332 Please recheck the 180 day window signed-in user (self-selected role: Analyst) · 12/19/2026, 1:32:38 PM

### 6c. Analyst sees on a card
Buttons: Comment, Copy summary, Reopen in explorer | note: Approved by signed-in user (self-selected role: Sales Lead) · 12/19/2026, 1:16:42 PM

### 7. Width 1024
horizontal overflow: 0px

### 7. Width 390
horizontal overflow: 0px

### 8. Night theme with drawer open
Drawer text still present: Decisions Demo persona: Nia Bell · Analyst Close

### 9. Errors from the browser console during the walk
console: Failed to load resource: net::ERR_INTERNET_DISCONNECTED
