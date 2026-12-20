// What: v3 edits after the first-time reader test: tags now say where each part runs, build-time tags, more terms.
// Prerequisites: v2 source of docs/diagrams/bundle-explorer-architecture.archify.json.
// Run: node scripts/diagrams/edit_architecture_v3.mjs
// Expected output: "v3 written", then run the Archify finalize command.
import fs from 'node:fs';
const f = 'docs/diagrams/bundle-explorer-architecture.archify.json';
const j = JSON.parse(fs.readFileSync(f, 'utf8'));
const n = Object.fromEntries(j.nodes.map(x => [x.id, x]));
Object.assign(n.source, { tag: 'public files' });
Object.assign(n.gold, { tag: 'runs in Fabric' });
Object.assign(n.model, { tag: 'runs in Fabric' });
Object.assign(n.script, { sublabel: 'read-only queries', tag: 'on a laptop' });
Object.assign(n.snapshot, { tag: 'on a laptop' });
Object.assign(n.d3, { tag: 'on a laptop' });
Object.assign(n.fabapp, { sublabel: 'same screen, sign-in only', tag: 'runs in Fabric' });
Object.assign(n.sqldb, { tag: 'runs in Fabric' });
Object.assign(n.claude, { tag: 'build time only' });
Object.assign(n.codex, { tag: 'build time only' });
j.cards[1].items = [
  'Gold tables: cleaned tables ready for reports. Semantic model: named measures on top',
  'Snapshot: a saved copy of the counts. D3: a chart library used for the explorer',
  'Rayfin: the Microsoft toolkit that builds and hosts a Fabric app',
  'Rows never edited: a decision is a new row. A mistake gets a new comment'
];
j.cards[2].items = [
  'Claude and Codex help build the project. They are not part of the running app',
  'Claude writes the briefs, runs the sign-in steps and checks, and reads saved rows back as proof',
  'Codex Terra writes the code, tests and reviews',
  'Roles in the app (Category Manager, Sales Lead, Analyst) are picked on screen, not checked by sign-in'
];
fs.writeFileSync(f, JSON.stringify(j, null, 2) + '\n');
console.log('v3 written');
