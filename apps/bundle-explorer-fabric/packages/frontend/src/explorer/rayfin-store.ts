// Persist decisions through Rayfin. Run npm test from the app root to check the adapter.
import { allowed, decisions, line, type Change, type DecisionStore, type Entry, type Role } from './decisions';
import { getRayfinClient, type AppClient } from '../lib/rayfin-client';
import type { DecisionRecord } from '@rayfin-app/shared';

export function rayfinStore(getClient: () => Promise<AppClient> = getRayfinClient): DecisionStore & { load(): Promise<void> } {
  let cache: Entry[] = [];
  let keys = new Map<number, string>();
  async function load() {
    const client = await getClient();
    const rows: DecisionRecord[] = [];
    let cursor: string | undefined;
    do {
      let query = client.data.Decision.select(['id', 'proposal_id', 'kind', 'payload', 'country', 'by', 'at', 'role', 'owner_id']).orderBy({ at: 'asc', id: 'asc' }).first(100);
      if (cursor) query = query.after(cursor);
      const page = await query.executePaginated();
      rows.push(...page.items as DecisionRecord[]);
      if (page.hasNextPage && !page.endCursor) throw Error('Could not read all decisions.');
      cursor = page.hasNextPage ? page.endCursor ?? undefined : undefined;
    } while (cursor);
    const proposalNumbers = new Map<string, number>();
    const nextKeys = new Map<number, string>();
    const entries: Entry[] = [];
    for (const row of rows) {
      // Any signed-in user can add rows, so skip a row that cannot be read instead of breaking the list for everyone.
      let payload: unknown;
      try { payload = row.kind === 'pin' ? JSON.parse(row.payload) : row.payload; } catch { continue; }
      const at = new Date(row.at);
      if (!Number.isFinite(at.getTime())) continue;
      if (row.kind === 'pin') {
        if (!payload || typeof payload !== 'object' || Array.isArray(payload)) continue;
        const pin = payload as Record<string, unknown>;
        if (typeof pin.action !== 'string' || typeof pin.expected !== 'string' || !pin.evidence ||
            typeof pin.evidence !== 'object' || Array.isArray(pin.evidence) ||
            typeof (pin.evidence as Record<string, unknown>).country !== 'string') continue;
        const id = entries.length + 1;
        proposalNumbers.set(row.proposal_id, id);
        nextKeys.set(id, row.proposal_id);
      }
      const id = proposalNumbers.get(row.proposal_id);
      if (!id) continue;
      entries.push({ kind: row.kind, payload, id, country: row.country, by: row.by, at: at.toISOString(), role: row.role } as Entry);
    }
    cache = entries;
    keys = nextKeys;
  }
  async function add(role: Role, change: Change) {
    if (!allowed(role, change.kind)) throw Error('This role cannot perform that action.');
    const client = await getClient();
    const session = client.auth.getSession();
    if (!session.isAuthenticated || !session.user) throw Error('Please sign in before saving.');
    let proposal_id: string;
    let country: string;
    let payload: string;
    if (change.kind === 'pin') {
      proposal_id = crypto.randomUUID();
      country = change.payload.evidence.country;
      payload = JSON.stringify({ ...change.payload, action: line(change.payload.action), expected: line(change.payload.expected) });
    } else {
      const row = decisions(cache).find(d => d.id === change.id);
      if (!row || (change.kind !== 'comment' && row.review)) throw Error('This proposal is no longer available for review.');
      proposal_id = keys.get(change.id)!;
      country = row.evidence.country;
      payload = line(change.payload);
    }
    await client.data.Decision.create({ proposal_id, kind: change.kind, payload, country, by: session.user.email || session.user.id, role, at: new Date(), owner_id: session.user.id });
    try { await load(); } catch { throw Error('The decision was saved, but the list could not refresh. Reload the app.'); }
  }
  return { load, list: () => cache.slice(), add };
}

