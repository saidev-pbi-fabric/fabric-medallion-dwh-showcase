// What: v4 edit: the node tags do not show on the picture, so the place where each part runs moves into the sublabels.
// Prerequisites: v3 source of docs/diagrams/bundle-explorer-architecture.archify.json.
// Run: node scripts/diagrams/edit_architecture_v4.mjs
// Expected output: "v4 written", then run the Archify finalize command.
import fs from 'node:fs';
const f = 'docs/diagrams/bundle-explorer-architecture.archify.json';
const j = JSON.parse(fs.readFileSync(f, 'utf8'));
const n = Object.fromEntries(j.nodes.map(x => [x.id, x]));
const s = { gold: 'tables in Fabric', model: 'measures in Fabric', script: 'runs on a laptop', snapshot: 'file on a laptop',
  d3: 'on a laptop, offline', fabapp: 'in Fabric, sign-in', sqldb: 'in Fabric, new rows', claude: 'build time only', codex: 'build time only' };
for (const [id, v] of Object.entries(s)) n[id].sublabel = v;
fs.writeFileSync(f, JSON.stringify(j, null, 2) + '\n');
console.log('v4 written');
