# Scripted walkthrough review

The most immediate risks are the incomplete mobile chart, ambiguous save failure, and the chance that a demo approval is mistaken for real authority. This review uses the supplied transcript and all ten screenshots. It does not establish performance across runs, verify access controls, or replace a person using the app.

## Top 5 problems

### 1. Mobile chart hides the add ons

Evidence: `09-width-390.png`, transcript step 7. At 390 pixels the ribbons continue beyond the visible chart area and the add on names and counts are absent from the screenshot. The transcript reports zero page horizontal overflow, which does not establish that the chart content is reachable. A first time user cannot see what the ribbons connect to or compare the add ons. Fix: present the mobile chart as a compact, labeled list or grid that fits the viewport, with the selected item and counts visible. Effort: M. Check whether the existing chart has an internal scroll affordance before implementing the change.

### 2. Offline save does not explain recovery

Evidence: transcript step 5d and `06-offline-save.png`. The form stays open and retains text, but says "Network error: Failed to fetch". A user may not know whether the proposal was saved or what to do next. Fix: for a confirmed offline failure, say "Not saved. Check your connection and try again", retaining the text. For an uncertain outcome, say the result is unknown and ask the user to check Decisions before retrying. Effort: M.

### 3. Demo approval can still be mistaken for authority

Evidence: transcript steps 3 and 6b, `03-drawer.png` and `07-history.png`. The picker says "Viewing as (demo role)" and saved entries say "self-selected role", so the earlier finding has improved. Yet the prominent status still says "Approved" and the person can select a Sales Lead role. A reader may treat this as a verified business approval. Fix: label the status and action as demo approval throughout this demo, and use verified roles before relying on approvals in production. Effort: S for demo labels, L for verified roles.

### 4. A signed in visitor sees another sign in screen

Evidence: transcript steps 1 and 1b, `01-sign-in.png`. The script reports an already signed in session but sees "Sign in to continue" for the first three seconds. This may make a user think their session expired or that another account is required. The evidence does not show why it appeared or whether it persists. Fix: investigate the authentication handoff and show a clear checking session state when that is what is happening. Effort: M, subject to the hosting platform's control of this screen.

### 5. First usable screen takes over eight seconds in this run

Evidence: transcript step 2. The Pin button appeared after 8,293 ms, with no skeleton text found by the script. The timing is one observation and button existence is only a proxy for usability. A first time user may wait without knowing whether the app is working. Fix: measure the loading stages across repeat visits and show a visible loading state while reducing the largest measured delay. Effort: M, pending diagnosis.

## Lower priority and prior review outcomes

### Finding decisions as the list grows remains untested

Evidence: transcript steps 3 and 6b, `03-drawer.png` and `07-history.png`. Three cards already extend below the screenshot and nine events occupy a long history. The earlier scalability concern remains plausible, but no large list was tested. A user may struggle to locate a decision. Fix: test with 20 and 200 realistic entries, then add a simple text search if finding items is slow. Effort: M.

### Updates from other users remain uncertain

Evidence: transcript step 3 and `03-drawer.png`. No refresh or last updated control is visible in the captured drawer. The earlier review identified possible stale cached data, but this walkthrough did not test another user. A user may act on an old status. Fix: verify the cross user refresh behavior, then add a refresh control and last updated time if needed. Effort: M.

### Labels and contrast deserve a direct check

Evidence: `02-first-screen.png`, `09-width-390.png` and `10-night-drawer.png`. "Orders with any bike type" sits beside add on totals and may be read as the total for each individual bike type. The Night drawer's small secondary text and subdued buttons appear less distinct than its main text, although the screenshot cannot establish a contrast failure. A user may misread a total or miss a control. Fix: clarify the heading as "Orders with this add on, all bike types" and measure small text and control contrast against the actual rendered colors in both themes. Effort: S for the label, measurement and any token adjustment.

### Console error is explained by the offline test, subject to timing

Evidence: transcript steps 5d and 9. The sole reported console error is `net::ERR_INTERNET_DISCONNECTED`, consistent with the deliberate offline test. The transcript does not timestamp it, so attribution is likely rather than proven. Unexpected errors could hide a separate failure. Fix: repeat the walkthrough with timestamps and check whether any errors occur outside the offline interval. Effort: S.

## Screenshot judgments

1. `01-sign-in.png`: Centered copy and button are legible, with no visible clipping. The sign in instruction is confusing in the reported existing session. This is a Fabric screen, so its styling may be outside the app's control.
2. `02-first-screen.png`: The light layout is organized and the selected ribbon is visible. The add on total heading needs clarification. The explanation extends below the screenshot, so its full content cannot be judged here.
3. `03-drawer.png`: Columns and cards are aligned, and empty columns are labeled. The second card continues below the viewport, which may be normal scrolling. Scroll reachability was not recorded. Status wording can overstate demo authority.
4. `04-analyst-pin-disabled.png`: The disabled button has an adjacent explanation. No visible text clipping. Its low emphasis is appropriate for a disabled control, but readability should still be checked on a real display.
5. `05-pin-form.png`: Labels, focus ring, evidence, audience, and permanence warning are visible. No visible clipping. The long evidence summary requires careful reading before save.
6. `06-offline-save.png`: Entered values remain visible and the form fits. The technical error does not state the save outcome or recovery step.
7. `07-history.png`: Entries are separated and role and time are visible. Further entries extend below the screenshot. Long histories may be hard to scan, but scrolling and search were not tested.
8. `08-width-1024.png`: Controls wrap into a second row without visible overlap. The chart fits the screenshot width and the transcript reports zero page overflow. The return panel is not visible in this viewport, so its placement and reachability need a scroll check.
9. `09-width-390.png`: Header and metrics fit, but the chart's right side and its add on labels are not visible. No page overflow does not prove internal chart content is accessible. The lower content continues beyond the screenshot.
10. `10-night-drawer.png`: Cards and text are visible without obvious clipping in the captured area. Secondary text and button boundaries are subdued. Contrast cannot be certified by eye; measure actual colors and inspect focus states.

## What changed since the earlier review

The save destination and audience are now stated in the form, and the permanence warning describes adding a corrective comment, confirmed by step 5 and `05-pin-form.png`. The script did not verify the actual audience or create a correction. Empty columns now say "None yet", confirmed by step 3b and `03-drawer.png`. The header now labels the demo persona and saved lines identify the author and self selected role, confirmed by steps 3 and 6b. Names in this evidence are replaced, so real identity display still needs a check.

The earlier uncertainty about offline behavior is partly resolved: step 5d shows retained text and an error, but its wording needs work. Successful save followed by failed refresh and expired sign in remain untested. Step 3c confirms Escape closed the drawer in that run. It does not establish focus return or Escape behavior in the proposal form. The earlier lack of evidence for the sign in screen and Night drawer is resolved by `01-sign-in.png` and `10-night-drawer.png`; initial empty state, loading visuals and theme persistence remain unverified. Step 3 reports a "Saved to Fabric." footer, though it is not visible in `03-drawer.png`.

## What is good

The selected bundle carries its counts and return window into the form, helping a user check the evidence before proposing an action, `02-first-screen.png` and `05-pin-form.png`. Empty field validation and the stated 160 character limit worked in steps 5b and 5c. The role restriction explains why Pin is disabled in steps 4 and 4b. Step 3c confirms Escape closes the drawer. History includes actions, role and time in step 6b. The light interface uses restrained surfaces, dark text and a pale evidence panel, while the Night drawer uses a dark surface and light text, broadly consistent with the local signature design system. Status is labeled as well as colored. Exact tokens, contrast ratios, typography and theme persistence were not verified.

## Five minute person checklist

1. Open an existing signed in session. Note whether sign in is requested again and whether the wait feels understandable.
2. At 390 pixels, find every add on and count, try the chart or grid, and reach the returns panel.
3. Read the demo role and an approved card. Say aloud whether the approval represents real authority.
4. Open the proposal form. Read the audience and permanence notices, then check empty fields and Escape, including where focus returns.
5. With a safe test connection, try an offline save. Decide whether the message explains the outcome and next step. Do not create a row.
6. In Night mode, read small card text and find every button and focus indicator on a normal display.
7. Find a named item in Decisions and History. Check whether the scrolling and labels make sense.
8. With a colleague in a permitted test, check visibility and refresh behavior, and verify the correction and export wording separately.

## Review limits

A script cannot judge whether a real user understands the evidence, trusts the demo labels appropriately, notices the mobile chart limitation, feels the wait is acceptable, or can comfortably read and operate controls with their own vision, device and assistive technology. It also cannot establish actual audience, cross user freshness, or an untested save outcome from these screenshots. The script performed no database writes, so this review cannot verify a successful save or correction.

The signature design system skill and its local `design.md` were read. The design repository was not updated because this brief allows only the review file to be written and prohibits network work. The humanizer skill was used for the prose. Fabric, Power BI, Jira, email, LinkedIn and build skills were skipped as requested for this read only review. The simpler proposed mobile option is a labeled list or existing grid, subject to checking it fits and preserves the evidence, rather than rebuilding the ribbon interaction.
