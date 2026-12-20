// Verify aggregate table checks with fake data. Requires installed dependencies; run npm test at the root for passing and failing cases.
import { describe, expect, it } from 'vitest';
import type { QueryTable } from '@microsoft/rayfin-connector-fabric-semanticmodel';
import { checkTable, percent } from './checks';

function table(names: string[], rows: unknown[][]): QueryTable {
  return { columns: names.map((name) => ({ name, dataType: 'unknown' })), rows };
}

describe('spike checks', () => {
  it('passes each expected aggregate, selecting the 2013 row by name', () => {
    expect(checkTable(1, table(['[NewBuyers]', 'Date[Year]'], [[3, 2012], [12521, 2013]])).pass).toBe(true);
    expect(checkTable(2, table(['[TouringOrders]', '[TouringWithHelmets]'], [[2154, 885]])).pass).toBe(true);
    expect(checkTable(3, table(['[Back90]', '[Eligible90]'], [[826, 7500]])).pass).toBe(true);
    expect(percent(826, 7500)).toBe('11.0%');
  });
  it('fails mismatched counts, even if the percentage rounds to the expected value', () => {
    expect(checkTable(1, table(['Date[Year]', '[NewBuyers]'], [[2013, 1]])).pass).toBe(false);
    expect(checkTable(2, table(['[TouringOrders]', '[TouringWithHelmets]'], [[2154, 884]])).pass).toBe(false);
    expect(checkTable(3, table(['[Back90]', '[Eligible90]'], [[825, 7500]])).pass).toBe(false);
  });
  it('reports a missing column', () => {
    expect(() => checkTable(1, table(['Date[Year]'], [[2013]]))).toThrow('Missing column [NewBuyers]');
  });
});
