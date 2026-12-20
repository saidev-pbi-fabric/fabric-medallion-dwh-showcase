// What: applies the v2 wording edits to the architecture diagram source (subtitle, plain sublabels, return arrow, terms card).
// Prerequisites: docs/diagrams/bundle-explorer-architecture.archify.json exists (v1).
// Run: node scripts/diagrams/edit_architecture_v2.mjs
// Expected output: "v2 written", then run the Archify finalize command.
import fs from 'node:fs';
const f = 'docs/diagrams/bundle-explorer-architecture.archify.json';
const j = JSON.parse(fs.readFileSync(f, 'utf8'));
j.meta.subtitle = 'Shows which add-ons buyers take with a bike, and whether those buyers come back.';
j.meta.legend.entries.dashed.label = 'build-time work by Claude or Codex';
const n = Object.fromEntries(j.nodes.map(x => [x.id, x]));
Object.assign(n.source, { sublabel: 'public bike shop orders', tag: 'CSV files' });
Object.assign(n.gold, { sublabel: 'cleaned sales tables', tag: 'in Fabric' });
Object.assign(n.model, { sublabel: 'sales measures', tag: 'query layer' });
Object.assign(n.script, { sublabel: 'runs on a laptop', tag: 'read-only' });
Object.assign(n.snapshot, { sublabel: 'counts, no customer rows', tag: 'one file' });
Object.assign(n.d3, { sublabel: 'local, works offline', tag: 'prototype' });
Object.assign(n.fabapp, { sublabel: 'same screen, sign-in only', tag: 'private app' });
Object.assign(n.sqldb, { sublabel: 'one row per decision', tag: 'rows never edited' });
Object.assign(n.claude, { sublabel: 'plans, checks, reads rows back', tag: 'build time' });
Object.assign(n.codex, { sublabel: 'writes code, tests, reviews', tag: 'build time' });
const fl = Object.fromEntries(j.flows.map(x => [x.id, x]));
fl.f2.label = 'shape for reports';
fl.f3.label = 'read-only query';
fl.f5.label = 'copied in';
fl.f6.label = 'copied in';
fl.f7.label = 'save decision';
fl.f9.label = 'writes app code';
j.flows.splice(7, 0, { id: 'f11', from: 'sqldb', to: 'fabapp', label: 'load decisions', variant: 'emphasis' });
j.cards = [
  { dot: 'emerald', title: 'What happens', items: [
    'Sample orders become cleaned tables and a model in one private Fabric workspace',
    'A read-only script saves counts only, with no customer rows, into one file',
    'Both apps use that file. The Fabric app also saves and loads decisions'] },
  { dot: 'violet', title: 'Words on this page', items: [
    'Gold tables: cleaned tables ready for reports. Semantic model: named measures on top',
    'Rayfin: the Microsoft toolkit that builds and hosts a Fabric app',
    'Rows never edited: a decision is a new row. A mistake gets a new comment'] },
  { dot: 'rose', title: 'Who does what', items: [
    'Claude writes the briefs, runs the sign-in steps and checks, and reads saved rows back as proof',
    'Codex Terra writes the code, tests and reviews',
    'Roles in the app (Category Manager, Sales Lead, Analyst) are picked on screen, not checked by sign-in'] }
];
fs.writeFileSync(f, JSON.stringify(j, null, 2) + '\n');
console.log('v2 written');
