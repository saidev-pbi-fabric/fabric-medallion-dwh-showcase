// Load and map semantic-model results. Requires the configured connector; npm test checks the mapping.
import type { SemanticModelQueryResult } from '@microsoft/rayfin-connector-fabric-semanticmodel'
import { querySemanticModel } from '@/hooks/use-semantic-model-query'
import { SemanticModelQueryError } from '@/lib/semantic-model-errors'
import type { Snapshot } from './data'
import journeys from '../queries/live/journeys.dax?raw'
import totals from '../queries/live/totals.dax?raw'
import totalsYear from '../queries/live/totals_year.dax?raw'
import bikeOrders from '../queries/live/bike_orders.dax?raw'
import pairs from '../queries/live/pairs.dax?raw'

type Table = Extract<SemanticModelQueryResult, {status: 'success'}>['table']
type Tables = {journeys: Table; totals: Table; totals_year: Table; bike_orders: Table; pairs: Table}

function rows(table: Table, required: string[]) {
  const names = table.columns.map(column => column.name.replace(/^.*\[([^\]]+)\]$/, '$1').toLowerCase())
  for (const column of required) if (!names.includes(column.toLowerCase())) throw new Error(`Missing semantic model column: ${column}`)
  return table.rows.map(row => Object.fromEntries(names.map((name, index) => [name, row[index]])))
}
const number = (value: unknown) => value == null ? 0 : Number(value)
const string = (value: unknown) => value == null ? '' : String(value)
const year = (value: unknown) => value == null ? null : Number(value)
const counts = (r: Record<string, unknown>) => ({sales: number(r.sales), orders: number(r.orders), buyers: number(r.buyers), new_buyers: number(r.newbuyers)})

export function toSnapshot(tables: Tables): Snapshot {
  const totalFields = ['Year', 'Sales', 'Orders', 'Buyers', 'NewBuyers']
  const journeyFields = ['fy', 'co', 'kind', 'k1', 'k2', 'buyers', 'came_back', 'later_bike', 'eligible30', 'back30', 'eligible60', 'back60', 'eligible90', 'back90', 'eligible180', 'back180']
  return {
    meta: {data_end: '2014-01-28', windows: [30, 60, 90, 180]},
    model_totals: rows(tables.totals, [...totalFields, 'Country']).map(r => ({year: year(r.year), country: string(r.country), ...counts(r)})),
    model_totals_year: rows(tables.totals_year, totalFields).map(r => ({year: year(r.year), ...counts(r)})),
    bike_orders: rows(tables.bike_orders, ['Year', 'Country', 'Subcategory', 'orders']).map(r => ({year: string(r.year), country: string(r.country), bike: string(r.subcategory), orders: number(r.orders)})),
    pairs: rows(tables.pairs, ['Year', 'Country', 'bike', 'addon', 'orders']).map(r => ({year: string(r.year), country: string(r.country), bike: string(r.bike), addon: string(r.addon), orders: number(r.orders), sales: 0})),
    journeys: rows(tables.journeys, journeyFields).map(r => ({first_year: string(r.fy), country: string(r.co), kind: string(r.kind), key1: string(r.k1), key2: string(r.k2), buyers: number(r.buyers), came_back: number(r.came_back), later_bike: number(r.later_bike), eligible30: number(r.eligible30), back30: number(r.back30), eligible60: number(r.eligible60), back60: number(r.back60), eligible90: number(r.eligible90), back90: number(r.back90), eligible180: number(r.eligible180), back180: number(r.back180)})),
  }
}

export async function loadLiveSnapshot(): Promise<Snapshot> {
  const results = await Promise.all([journeys, totals, totalsYear, bikeOrders, pairs].map(query => querySemanticModel('sm_dwh_sales', query)))
  const tables = results.map(result => {
    if (result.status !== 'success') throw new SemanticModelQueryError(result.error)
    return result.table
  })
  return toSnapshot({journeys: tables[0], totals: tables[1], totals_year: tables[2], bike_orders: tables[3], pairs: tables[4]})
}
