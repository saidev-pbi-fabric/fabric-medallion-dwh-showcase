// Verify Decision metadata. Run npm test from the app root; all assertions should pass.
import { describe, expect, it } from 'vitest';
import { getEntityMetadata, ClaimRef, FieldRef } from '@microsoft/rayfin-core';
import { Decision } from '../../data/src/Decision';

describe('Decision permissions', () => {
  it('limits each text field and assigns action policies', () => {
    const meta = getEntityMetadata(Decision);
    for (const name of ['proposal_id', 'kind', 'payload', 'country', 'by', 'role', 'owner_id']) {
      expect(meta.fields[name].max).toBeGreaterThan(0);
    }
    const rules = meta.roles!;
    const rule = (action: string) => rules.find(r => r.actions.includes(action as 'read'))!;
    expect(rule('read').policy).toBeUndefined();
    expect(rules.some(r => r.actions.some(a => (a as string) === 'update' || (a as string) === 'delete' || (a as string) === '*'))).toBe(false);
    for (const action of ['create']) {
      const check = rule(action).policy!.check;
      const fields = new Proxy({}, { get: (_, name) => new FieldRef(String(name)) });
      const claims = { sub: new ClaimRef('sub') };
      const text = check(claims as never, fields as never).toString();
      expect(text).toContain('@claims.sub eq @item.owner_id');
      if (action === 'create') {
        for (const value of ['pin', 'approve', 'reject', 'comment', 'Category Manager', 'Sales Lead', 'Analyst']) expect(text).toContain(value);
      }
    }
  });
});

