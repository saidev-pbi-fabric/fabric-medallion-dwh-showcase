#!/bin/bash
# What: runs the ordered Codex Terra steps of PLAN-portfolio-complete.md one after another through the brief gate.
# Prerequisites: bash, codex CLI, ~/.claude/scripts/codex_brief_gate.sh, run from the repo root on feature/11-process-pages.
# Run: bash scripts/portfolio/run_flow.sh   (log lines go to docs/portfolio/flow/run.log)
# Expected output: STEP <n> OK or STOP <n> <reason>; each OK step is committed locally. Never pushes.
set -u
F=docs/portfolio/flow
steps=(
 "b01-readme|README.md"
 "b02-decisions|docs/decisions.md"
 "b03-evidence|docs/proofs/reconciliation.md docs/proofs/INDEX.md docs/cost-and-capacity.md"
 "b04-classify|docs/portfolio/id-classification.md"
 "b05-sanitize|docs/portfolio/sanitize-report.md"
)
for s in "${steps[@]}"; do
  name="${s%%|*}"; files="${s#*|}"
  echo "$(date +%T) START $name" >> $F/run.log
  bash ~/.claude/scripts/codex_brief_gate.sh $F/$name.md $F/codex-$name.log -m gpt-6.1-terra >/dev/null 2>&1
  if ! tail -1 $F/codex-$name.log | grep -q "^exit 0"; then echo "STOP $name codex failed" | tee -a $F/run.log; exit 1; fi
  for f in $files; do [ -s "$f" ] || { echo "STOP $name missing $f" | tee -a $F/run.log; exit 1; }; done
  if grep -l "—" $files >/dev/null 2>&1; then echo "STOP $name em dash found" | tee -a $F/run.log; exit 1; fi
  if [ "$name" = "b05-sanitize" ]; then git add -u; fi
  git add $files $F/$name.md 2>/dev/null
  git commit -q -m "Portfolio flow $name (Codex Terra draft, checked by script)

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>" >/dev/null 2>&1
  echo "$(date +%T) STEP $name OK" | tee -a $F/run.log
done
echo "FLOW DONE" | tee -a $F/run.log
