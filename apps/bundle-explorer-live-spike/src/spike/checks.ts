// Parse and check aggregate query tables. Requires the semantic model result contract; run npm test at the root to verify counts and percentages.
import type { QueryTable } from '@microsoft/rayfin-connector-fabric-semanticmodel';

export type Check = { name: string; expected: string; actual: string; pass: boolean };

function index(table: QueryTable, name: string): number {
  const found = table.columns.findIndex((column) => column.name === name);
  if (found < 0) throw new Error(`Missing column ${name}. Returned columns: ${table.columns.map((column) => column.name).join(', ')}`);
  return found;
}

function numberAt(row: unknown[], position: number, name: string): number {
  const value = row[position];
  if (typeof value !== 'number' || !Number.isFinite(value)) throw new Error(`Invalid numeric value in ${name}.`);
  return value;
}

export function percent(numerator: number, denominator: number): string {
  if (denominator <= 0) throw new Error('Percentage denominator must be positive.');
  return `${(100 * numerator / denominator).toFixed(1)}%`;
}

export function checkTable(query: number, table: QueryTable): Check {
  if (query === 1) {
    const year = index(table, 'Date[Year]');
    const buyers = index(table, '[NewBuyers]');
    const rows = table.rows.filter((row) => row[year] === 2013);
    if (rows.length !== 1) throw new Error(`Expected one row for 2013; received ${rows.length}.`);
    const actual = numberAt(rows[0], buyers, '[NewBuyers]');
    return { name: 'Q1 New buyers in 2013', expected: '12521', actual: String(actual), pass: actual === 12521 };
  }
  if (table.rows.length !== 1) throw new Error(`Expected one aggregate row; received ${table.rows.length}.`);
  const row = table.rows[0];
  if (query === 2) {
    const orders = numberAt(row, index(table, '[TouringOrders]'), '[TouringOrders]');
    const helmets = numberAt(row, index(table, '[TouringWithHelmets]'), '[TouringWithHelmets]');
    const value = percent(helmets, orders);
    return { name: 'Q2 Touring orders with helmets', expected: '41.1% (885 of 2154)', actual: `${value} (${helmets} of ${orders})`, pass: value === '41.1%' && helmets === 885 && orders === 2154 };
  }
  if (query === 3) {
    const back = numberAt(row, index(table, '[Back90]'), '[Back90]');
    const eligible = numberAt(row, index(table, '[Eligible90]'), '[Eligible90]');
    return { name: 'Q3 Returned within 90 days', expected: '11.0% (826 of 7500)', actual: `${percent(back, eligible)} (${back} of ${eligible})`, pass: back === 826 && eligible === 7500 };
  }
  throw new Error(`Unknown query ${query}.`);
}
