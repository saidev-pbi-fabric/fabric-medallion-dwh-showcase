// What: v6 edits: remove node tags (the viewer shows them as a second line, so text repeated), rename the D3 box,
//       explain the counts file, add a card on why the apps read a file and not the model.
// Prerequisites: v5 source of docs/diagrams/bundle-explorer-architecture.archify.json.
// Run: node scripts/diagrams/edit_architecture_v6.mjs
// Expected output: "v6 written", then run the Archify finalize command.
import fs from 'node:fs';
const f = 'docs/diagrams/bundle-explorer-architecture.archify.json';
const j = JSON.parse(fs.readFileSync(f, 'utf8'));
for (const x of j.nodes) delete x.tag;
const n = Object.fromEntries(j.nodes.map(x => [x.id, x]));
j.stages[2].label = 'Counts file';
Object.assign(n.script, { label: 'Export script', sublabel: 'run by hand, laptop' });
Object.assign(n.snapshot, { label: 'snapshot.json', sublabel: 'saved counts, laptop' });
Object.assign(n.d3, { label: 'Local explorer', sublabel: 'first version, D3 charts' });
Object.assign(n.fabapp, { sublabel: 'same screen, in Fabric' });
j.cards = [
  { dot: 'emerald', title: 'What happens', items: [
    'Sample orders become cleaned tables and a model in one private Fabric workspace',
    'A script reads the model once and saves counts only, with no customer rows, to one file (the snapshot)',
    'Both apps read that file. The Fabric app also saves and loads decisions in its database'] },
  { dot: 'amber', title: 'Why a file, not a live model link', items: [
    'The local explorer came first. The project rule was that it never connects to Fabric',
    'The file holds counts only, so no customer row can reach either app',
    'The Fabric app kept the same file. Fabric Apps can query a semantic model [docs], but we have not tried it'] },
  { dot: 'violet', title: 'Words on this page', items: [
    'Gold tables: cleaned tables ready for reports. Semantic model: named measures on top',
    'Local explorer: the first version of the screen, built with D3, a chart library. It runs on a laptop',
    'Rayfin: the Microsoft toolkit that builds and hosts a Fabric app',
    'Rows never edited: a decision is a new row. A mistake gets a new comment'] },
  { dot: 'rose', title: 'Who does what', items: [
    'Claude and Codex help build the project. They are not part of the running app',
    'Claude writes the briefs, runs the sign-in steps and checks, and reads saved rows back as proof',
    'Codex Terra writes the code, tests and reviews',
    'Roles in the app (Category Manager, Sales Lead, Analyst) are picked on screen, not checked by sign-in'] }
];
fs.writeFileSync(f, JSON.stringify(j, null, 2) + '\n');
console.log('v6 written');
