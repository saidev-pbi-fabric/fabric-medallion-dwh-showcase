// Verify model mapping and failures. Requires Vitest; npm test reports the results.
import { expect, test, vi } from 'vitest'
import { loadLiveSnapshot, toSnapshot } from './live'
import { querySemanticModel } from '@/hooks/use-semantic-model-query'

vi.mock('@/hooks/use-semantic-model-query', () => ({querySemanticModel: vi.fn()}))
const table = (names: string[], values: unknown[]) => ({columns: names.map(name => ({name: `[${name}]`, dataType: 'unknown'})), rows: [values]})
const fake = () => ({
  totals: table(['Year', 'Country', 'Sales', 'Orders', 'Buyers', 'NewBuyers'], [2013, 'Australia', 100, 4, 3, null]),
  totals_year: table(['Year', 'Sales', 'Orders', 'Buyers', 'NewBuyers'], [2013, 100, 4, 3, 2]),
  bike_orders: table(['Year', 'Country', 'Subcategory', 'orders'], [2013, 'Australia', 'Touring Bikes', 4]),
  pairs: table(['Year', 'Country', 'bike', 'addon', 'orders'], [2013, 'Australia', 'Touring Bikes', 'Helmets', 2]),
  journeys: table(['fy', 'co', 'kind', 'k1', 'k2', 'buyers', 'came_back', 'later_bike', 'eligible30', 'back30', 'eligible60', 'back60', 'eligible90', 'back90', 'eligible180', 'back180'], [2013, 'Australia', 'pair', 'Touring Bikes', 'Helmets', 3, 1, 0, 3, 1, 3, 1, 2, 1, 1, null]),
})
test('maps aligned columns, years and blank counts', () => {
  const result = toSnapshot(fake())
  expect(result.model_totals[0]).toEqual({year: 2013, country: 'Australia', sales: 100, orders: 4, buyers: 3, new_buyers: 0})
  expect(result.bike_orders[0]).toMatchObject({year: '2013', bike: 'Touring Bikes'})
  expect(result.pairs[0]).toMatchObject({addon: 'Helmets', sales: 0})
  expect(result.journeys[0]).toMatchObject({first_year: '2013', key1: 'Touring Bikes', back180: 0})
})
test('rejects a missing column', () => {
  const tables = fake(); tables.pairs.columns.pop()
  expect(() => toSnapshot(tables)).toThrow('Missing semantic model column: orders')
})
test('preserves query failure diagnostics', async () => {
  vi.mocked(querySemanticModel).mockResolvedValue({status: 'error', error: {category: 'query', code: 'bad-dax', message: 'Query failed'}, requestId: ''})
  await expect(loadLiveSnapshot()).rejects.toMatchObject({message: 'Query failed', category: 'query', code: 'bad-dax'})
  expect(querySemanticModel).toHaveBeenCalledTimes(5)
})
test('runtime files do not import the test fixture', () => {
  const runtime = import.meta.glob(['/src/**/*.{ts,tsx,js,jsx}', '!/src/**/*.spec.{ts,tsx}', '!/src/test/**'], {query: '?raw', import: 'default', eager: true})
  for (const source of Object.values(runtime)) expect(source).not.toContain('model-rows.fixture.json')
})
