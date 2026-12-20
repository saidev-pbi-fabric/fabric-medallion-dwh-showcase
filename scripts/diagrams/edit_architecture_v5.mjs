// What: v5 edit after the second reader test: subtitle defines "come back", script says it runs by hand, build roles say "build".
// Prerequisites: v4 source of docs/diagrams/bundle-explorer-architecture.archify.json.
// Run: node scripts/diagrams/edit_architecture_v5.mjs
// Expected output: "v5 written", then run the Archify finalize command.
import fs from 'node:fs';
const f = 'docs/diagrams/bundle-explorer-architecture.archify.json';
const j = JSON.parse(fs.readFileSync(f, 'utf8'));
const n = Object.fromEntries(j.nodes.map(x => [x.id, x]));
j.meta.subtitle = 'Shows which add-ons buyers take with a bike, and whether first-time buyers order again.';
n.script.sublabel = 'run by hand, laptop';
n.claude.label = 'Claude (build)';
n.codex.label = 'Codex Terra (build)';
fs.writeFileSync(f, JSON.stringify(j, null, 2) + '\n');
console.log('v5 written');
