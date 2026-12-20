# B4 handoff: fix round 2

1. Cards: Added the cardVisual divider with selector id default, show false, width 0D and transparency 100D to all four cards. Kept the existing container divider entries. Added 3D vertical spacing between value and label to address clipping. A fresh render is needed to confirm the lines are gone and all four labels are fully visible.
2. Summary button: Retained the existing B4 implementation; not changed in this round.
3. Matrix: Retained the existing B4 implementation; not changed in this round.
4. Chart: Retained the existing B4 implementation; not changed in this round.
5. Text strip: Retained the existing B4 implementation; not changed in this round.

Validator: failed with two existing slicer height errors outside the allowed files and one title height warning. No card errors were reported. Hashes were updated after validation. The layer check was not run. No fresh screenshot was captured, so visual readability remains unverified.

Real project practice needs a fresh rendered review and stakeholder sign-off. The course's static build and validator alone do not establish readability or accessibility. The brief's 104 px cards are shorter than the design guide's 130-150 px recommendation; changing their size is outside this fix round.

Validator last line: result failed, errorCount 2, warningCount 1.