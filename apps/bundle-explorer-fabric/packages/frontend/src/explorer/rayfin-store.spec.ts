// Exercise remote decision caching and authorization. Run npm test from the app root.
import { describe, expect, it, vi } from 'vitest';
import { rayfinStore } from './rayfin-store';

const pin = { kind: 'pin' as const, payload: { action: 'Try', expected: 'Gain', evidence: { country: 'All' } } };
function fixture(rows: object[] = []) {
  const create = vi.fn(async (row) => { rows.push({ ...row, id: crypto.randomUUID() }); });
  const after = vi.fn();
  const api = { select: vi.fn(() => ({ orderBy: () => ({ first: () => ({ after, executePaginated: async () => ({ items: rows, hasNextPage: false, endCursor: null }) }) }) })), create };
  const client = { auth: { getSession: () => ({ isAuthenticated: true, user: { id: 'user-1', email: 'user@example.com' } }) }, data: { Decision: api } };
  return { store: rayfinStore(async () => client as never), create };
}
describe('remote decisions', () => {
  it('stamps the authenticated user and refuses an invalid role', async () => {
    const { store, create } = fixture();
    await expect(store.add('Analyst', pin as never)).rejects.toThrow('role');
    await store.add('Category Manager', pin as never);
    expect(create).toHaveBeenCalledWith(expect.objectContaining({ owner_id: 'user-1', by: 'user@example.com' }));
    expect(store.list()).toHaveLength(1);
  });
  it('surfaces a server refusal', async () => {
    const { store, create } = fixture();
    create.mockRejectedValueOnce(new Error('Denied'));
    await expect(store.add('Category Manager', pin as never)).rejects.toThrow('Denied');
  });
});


it('follows cursors across 100 rows and rebuilds proposal ids from event order', async () => {
  const base = { kind: 'pin', payload: JSON.stringify(pin.payload), country: 'All', by: 'a', role: 'Category Manager', at: new Date(), owner_id: 'a' };
  const rows = Array.from({ length: 101 }, (_, i) => ({ ...base, id: String(i), proposal_id: String(i) }));
  rows.splice(1, 0, { ...base, id: 'comment', proposal_id: '0', kind: 'comment', payload: 'hello' });
  const after = vi.fn();
  const select = () => {
    let cursor = '';
    const query = {
      orderBy: () => query, first: () => query,
      after: (value: string) => { cursor = value; after(value); return query; },
      executePaginated: async () => cursor ? { items: rows.slice(100), hasNextPage: false, endCursor: null } : { items: rows.slice(0, 100), hasNextPage: true, endCursor: 'next' },
    };
    return query;
  };
  const store = rayfinStore(async () => ({ data: { Decision: { select } } }) as never);
  await store.load();
  expect(after).toHaveBeenCalledWith('next');
  expect(store.list()).toHaveLength(102);
  expect(store.list().slice(0, 3).map(row => row.id)).toEqual([1, 1, 3]);
});

describe('bad rows from other users', () => {
  const good = { kind: 'pin', payload: JSON.stringify(pin.payload), country: 'All', by: 'a', role: 'Category Manager', at: new Date(), owner_id: 'a', id: '1', proposal_id: 'p1' };
  it('skips a comment that points at a missing proposal and keeps the rest', async () => {
    const { store } = fixture([good, { ...good, id: '2', kind: 'comment', payload: 'orphan', proposal_id: 'missing' }]);
    await store.load();
    expect(store.list()).toHaveLength(1);
  });
  it('skips a pin whose payload is not valid JSON', async () => {
    const { store } = fixture([good, { ...good, id: '3', proposal_id: 'p3', payload: 'not json' }]);
    await store.load();
    expect(store.list()).toHaveLength(1);
  });
  it('skips invalid dates without losing valid rows', async () => {
    const { store } = fixture([{ ...good, id: 'bad', proposal_id: 'bad', at: 'invalid' }, good]);
    await store.load();
    expect(store.list()).toHaveLength(1);
  });
  it('skips malformed pin shapes and their dependent events', async () => {
    const bad = [null, [], {}, { action: 'a', expected: 'b', evidence: null }, { action: 1, expected: 'b', evidence: { country: 'All' } }, { action: 'a', expected: 'b', evidence: {} }];
    const rows = bad.map((payload, i) => ({ ...good, id: String(i), proposal_id: String(i), payload: JSON.stringify(payload) }));
    const { store } = fixture([...rows, { ...good, kind: 'comment', proposal_id: '0', payload: 'orphan' }, good]);
    await store.load();
    expect(store.list()).toHaveLength(1);
  });
});
