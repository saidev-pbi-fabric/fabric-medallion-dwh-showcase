# First-time persona review of Fabric Decisions

I reviewed the six supplied screenshots as a category manager with five minutes to decide what to do. This is a static review. I did not sign in, use the app, or test a second user. The selected role is a course simplification, not production authorization. The proof README confirms that it is picked by the user and is not verified against organizational roles.

## Top 5 problems

### 1. A chosen persona can look like verified authority

What I saw: `01-explorer.png` shows "Viewing as" and "Category Manager". `02-decisions-columns.png` shows "Proposed by signed-in user (Category Manager)" and "Approved by signed-in user (Sales Lead)". The proof README says users pick the role and the database cannot verify that they hold it. The line could make me believe a Sales Lead actually approved the proposal, even though a signed-in user can select that persona.

Why it hurts: I may trust an approval as an organizational authorization when it is only a demo role selection.

Fix: For this demo, label the picker "Demo role, self selected" and show "self selected role" beside each saved role. For real use, replace the picker with verified roles from Entra groups. Effort: S for the labels, L for verified roles.

### 2. The save destination and audience are unclear

What I saw: `05-pin-form.png` says "Pin as proposal" and "Save proposal", but does not say where the proposal goes or who can see it. `02-decisions-columns.png` shows a shared looking Decisions drawer and saved names, but no audience explanation. The handoff `docs/app/r6-handoff.md` says reads are unrestricted for authenticated users. The proof README reports persistence after reload.

Why it hurts: In my first minute I cannot tell whether a proposal is private, local to my browser, or visible to colleagues. I could enter a sensitive comment under the wrong assumption.

Fix: Add a short line beside Save proposal: "Saved to the app's Fabric database. All users signed in to this app can see proposals and comments." Confirm the audience against the deployed configuration before shipping that copy. Effort: S.

### 3. The form does not warn that mistakes remain in history

What I saw: `05-pin-form.png` offers "Save proposal" without an explanation of permanence. `03-history.png` shows proposed, approved, and commented entries, but no edit or delete controls or advance warning. The proof README says update and delete operations do not exist and history is append only.

Why it hurts: If I pin a typo, the original remains. I cannot tell from these screens how to correct it or whether a later comment is the intended correction. A comment would add context, not erase the original.

Fix: Add a line above Save proposal: "Saved entries cannot be edited or deleted. Check your text before saving. Add a comment to explain a correction." Validate the comment workflow before presenting it as the remedy. Effort: S.

### 4. Saving failures and recovery are not visible in the evidence

What I saw: `05-pin-form.png` shows the normal form only. No supplied screenshot shows a refused role, offline save, or expired sign-in. `docs/app/r6-handoff.md` says a test displayed a server rejection in the editor, and that a successful write followed by a failed refresh reports the save and asks for a reload. It does not establish the deployed wording or placement for each failure.

Why it hurts: I cannot tell whether the app would explain a failed save next to the action, preserve my text, or distinguish a failed save from a saved proposal that needs a reload. Retrying an uncertain save could create confusion.

Fix: Show a plain language message in the form next to Save proposal, preserve the entered text, and give the appropriate next step for each case. Explicitly distinguish "not saved" from "saved, reload to see it". Effort: M. Verify each case in the deployed app before claiming it works.

### 5. Finding a proposal will become difficult as the list grows

What I saw: `02-decisions-columns.png` shows two TEST proposals in one Approved column, with the second card already extending below the 768 pixel screenshot. The visible drawer has status columns and a History tab, but no visible search or filter. `03-history.png` already shows six separate events for two proposals. The handoff says the adapter reads pages into a cache and tests cover paging over 100 records, but this is not a visual or performance test of a large drawer.

Why it hurts: At 20 proposals I may need substantial scrolling to find one. At 200, both the card list and history could be hard to scan. The screenshots do not establish actual scrolling behavior, load time, or whether controls appear elsewhere.

Fix: Add a text search for proposal action and a compact status filter in Decisions, and let History search the same proposal text. Effort: M. Test with 20 and 200 realistic proposals before deciding whether further pagination is needed.

## Lower priority

### 1. Status is easy to miss when columns are empty

What I saw: `02-decisions-columns.png` shows "Proposed (0)" and "Rejected (0)" above blank columns. Why it hurts: I have to infer whether there are no items or the list has not loaded. Fix: Add "No proposals" and "No rejected proposals" in the respective empty columns. Effort: S.

### 2. Two identities can be confused

What I saw: `02-decisions-columns.png` identifies "Mira Cole · Category Manager" in the drawer header while cards say "signed-in user". `04-analyst-view.png` changes the header to "Nia Bell · Analyst" while saved lines still say "signed-in user". The supplied screenshots have signed-in names replaced for review, so the deployed names may be different. Why it hurts: I cannot determine from the screenshots whether the header is a demo persona or the authenticated identity, or whether the real app makes that distinction clear. Fix: Label the header as the demo persona and label saved authors as signed-in users. Effort: S.

### 3. Updates from colleagues may not appear immediately

What I saw: `02-decisions-columns.png` presents counts without a visible refresh or last updated indication. `docs/app/r6-handoff.md` says the cache is not a live subscription and can become stale when another user changes decisions. Why it hurts: I might work from an old status while a colleague has already acted. Fix: Add a Refresh decisions control and show when the list was last refreshed. Effort: M.

### 4. The evidence does not cover the other Fabric surfaces

What I saw: The supplied screenshots show the explorer, decision drawer, form, history, and explorer night theme. They do not show the sign-in page, loading, a "Saved to Fabric" footer, an initial empty state, or the drawer in night mode. `docs/app/r6-handoff.md` identifies initial load errors and reload recovery. Why it hurts: I cannot judge whether those surfaces feel finished or match the explorer, nor whether the footer wording is present or accurate. Fix: Capture and review those states in both themes, then align any mismatched surfaces with the existing design tokens. Effort: S for review, implementation depends on findings.

## What is good and should not change

`01-explorer.png` connects the selected ribbon to a named bundle, order count, return window, and eligible buyer count. The explanation of follow-up makes the zero return rate easier to interpret. `05-pin-form.png` carries the evidence into the proposal form, so I can check the context before saving. `02-decisions-columns.png` labels each status as well as using color, and `03-history.png` places action, text, role, and time together. Keep those cues.

The light explorer and drawer use restrained neutral surfaces, readable dark text, and a pale evidence panel. `06-night.png` shows an explorer theme with a dark canvas and light text. These visible choices fit the intent of the signature design system. Exact token values, contrast, theme persistence, and the unseen Fabric surfaces cannot be verified from screenshots. The local design reference was read, but its repository was not updated because this review permits writing only this file.

## Review limits

The review used the screenshots, `docs/proofs/fabric-decisions/README.md`, `docs/app/r6-handoff.md`, and the local signature design system reference. The README describes later fixes to append only behavior and unreadable rows, so its newer proof supersedes the older handoff where they differ. The handoff's paging tests use fake clients and do not prove deployed large list behavior. No Fabric, Power BI, Jira, email, LinkedIn, or build skills were used because the brief makes this a read-only persona review. The signature design system and humanizer skills were used for visual comparison and prose.
