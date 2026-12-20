// What: one-time patch of rayfin-store.ts so bad rows from other users are skipped instead of breaking the whole list.
// Run: node scripts/fabric_app/patch_store_tolerant.mjs   Expected: prints "patched".
import { readFileSync, writeFileSync } from 'node:fs'
const f = 'apps/bundle-explorer-fabric/packages/frontend/src/explorer/rayfin-store.ts'
let s = readFileSync(f, 'utf8')
const oldLoop = s.slice(s.indexOf('    for (const row of rows) {'), s.indexOf('    cache = entries;'))
const newLoop = `    for (const row of rows) {
      // Any signed-in user can add rows, so skip a row that cannot be read instead of breaking the list for everyone.
      let payload: unknown;
      try { payload = row.kind === 'pin' ? JSON.parse(row.payload) : row.payload; } catch { continue; }
      if (row.kind === 'pin') {
        const id = entries.length + 1;
        proposalNumbers.set(row.proposal_id, id);
        nextKeys.set(id, row.proposal_id);
      }
      const id = proposalNumbers.get(row.proposal_id);
      if (!id) continue;
      entries.push({ kind: row.kind, payload, id, country: row.country, by: row.by, at: new Date(row.at).toISOString(), role: row.role } as Entry);
    }
`
s = s.replace(oldLoop, newLoop)
writeFileSync(f, s.replace(/\r?\n/g, '\n'))
console.log('patched')
