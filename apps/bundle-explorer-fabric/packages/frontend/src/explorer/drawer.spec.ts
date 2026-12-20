// Check that a rejected save appears in the editor. Run npm test from the app root.
import { fireEvent, waitFor } from '@testing-library/dom';
import { afterEach, expect, it, vi } from 'vitest';
import shell from './shell.html?raw';
import { setupDecisions } from './drawer';
import { freeze, type Entry } from './decisions';
import { startExplorer } from './main';

afterEach(() => { document.body.replaceChildren(); vi.restoreAllMocks(); vi.unstubAllGlobals(); });
it('keeps the picker reachable when reopening a legacy window', () => {
  vi.stubGlobal('matchMedia', () => ({ matches: true, addEventListener: vi.fn() }));
  vi.stubGlobal('SVGPathElement', SVGElement);
  document.body.innerHTML = `<div id="explorer">${shell}</div>`;
  vi.spyOn(HTMLCanvasElement.prototype, 'getContext').mockReturnValue({translate:vi.fn(),clearRect:vi.fn()} as unknown as CanvasRenderingContext2D);
  const evidence = freeze({bike:'Mountain Bikes',addon:'Helmets',year:'2013',country:'All',windowDays:60});
  const entries:Entry[] = [{kind:'pin',id:1,country:'All',by:'Demo',role:'Category Manager',at:'2020-01-01T00:00:00Z',payload:{action:'Old proposal',expected:'Review',evidence}}];
  const drawer = document.querySelector<HTMLDialogElement>('.drawer')!;
  drawer.showModal = vi.fn();
  drawer.close = vi.fn();
  startExplorer({list:()=>entries,add:()=>{}});
  fireEvent.click(document.querySelector('.open')!);
  fireEvent.click([...document.querySelectorAll('button')].find(button=>button.textContent==='Reopen in explorer')!);
  const radios = [...document.querySelectorAll<HTMLButtonElement>('[role=radio]')];
  expect(radios.map(radio=>radio.getAttribute('aria-checked'))).toEqual(['false','false']);
  expect(radios.map(radio=>radio.tabIndex)).toEqual([0,-1]);
  expect(document.querySelector('.saved-window')?.textContent).toBe('Saved decision window: 60 days');
  fireEvent.click(radios[1]);
  expect(radios[1].getAttribute('aria-checked')).toBe('true');
  expect(document.querySelector<HTMLElement>('.saved-window')!.hidden).toBe(true);
});
it('shows a compact old saved decision with all evidence and short authors', () => {
  vi.stubGlobal('matchMedia', () => ({ matches: true }));
  document.body.innerHTML = `<div id="explorer">${shell}</div>`;
  const evidence = {...freeze({bike:'Mountain Bikes',addon:'Helmets',year:'2013',country:'All',windowDays:90}),
    windowDays:60 as const, paired:12, orders:40, share:.3, buyers:20, eligible:10, back:2, rate:.2, cutoff:'2014-01-28'};
  const actor = {id:1,country:'All',by:['reader','example.test'].join('@'),at:'2020-01-02T12:00:00Z',role:'Category Manager' as const};
  const events:Entry[] = [
    {...actor,kind:'pin',payload:{action:'Offer',expected:'More orders',evidence}},
    {...actor,kind:'comment',payload:'Check'},
    {...actor,role:'Sales Lead',kind:'approve',payload:'Agreed'},
  ];
  const drawer = document.querySelector<HTMLDialogElement>('.drawer')!;
  drawer.showModal = vi.fn();
  setupDecisions({list:()=>events,add:()=>{}},()=>({bike:'Mountain Bikes',addon:'Helmets',year:'2013',country:'All',windowDays:90}),()=>{});
  fireEvent.click(document.querySelector('.open')!);
  const card = document.querySelector('.proposal')!;
  const lines = [...card.querySelectorAll('.evidence > *')].map(node=>node.textContent);
  expect(lines).toHaveLength(3);
  expect(lines[0]).toContain('Mountain Bikes + Helmets · 2013 · All countries');
  expect(lines[1]).toContain('12 of 40 orders (30.0%) · 20 first-time buyers');
  expect(lines[2]).toContain('2 of 10 eligible returned within 60 days (20.0%)');
  expect(lines[2]).toContain('2014-01-28');
  expect(lines[2]).toContain('Small group');
  for (const node of card.querySelectorAll('small')) {
    expect(node.textContent).toContain('reader · demo role (self-selected):');
    expect(node.textContent).not.toContain('@');
    expect(node.textContent).toContain('2020');
  }
  fireEvent.click(document.querySelector('.log')!);
  const authors = [...document.querySelectorAll('.content li small')].map(node=>node.textContent);
  expect(authors).toHaveLength(3);
  for (const author of authors) expect(author).toContain('reader · demo role (self-selected):');
});
it('labels the role picker as a demo role', () => {
  document.body.innerHTML = shell;
  expect(document.querySelector('label:has([name=role])')!.textContent).toContain('Viewing as (demo role)');
});
it('shows the server refusal without closing the editor', async () => {
  vi.stubGlobal('matchMedia', () => ({ matches: true }));
  document.body.innerHTML = `<div id="explorer">${shell}</div>`;
  const editor = document.querySelector<HTMLDialogElement>('.editor')!;
  editor.showModal = vi.fn();
  editor.close = vi.fn();
  setupDecisions({ list: () => [], add: async () => { throw Error('Refused by server'); } },
    () => ({ bike: 'Touring Bikes', addon: 'Helmets', year: '2013', country: 'All', windowDays: 90 }), () => {});
  fireEvent.click(document.querySelector('.pin')!);
  fireEvent.input(document.querySelector('[name=action]')!, { target: { value: 'Action' } });
  fireEvent.input(document.querySelector('[name=expected]')!, { target: { value: 'Result' } });
  fireEvent.submit(document.querySelector('.editor form')!);
  await waitFor(() => expect(document.querySelector('.editor [role=alert]')!.textContent).toBe('Refused by server'));
  expect(editor.close).not.toHaveBeenCalled();
});
