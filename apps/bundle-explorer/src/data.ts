// Aggregate the local snapshot. npm test checks rates and counts after npm install.
import snapshot from '../data/snapshot.json'

export const bikes = ['Road Bikes', 'Mountain Bikes', 'Touring Bikes']
export const countries = ['All', ...new Set(snapshot.model_totals.map(row => row.country).sort())]
export const cutoff = snapshot.meta.data_end

// Stable row order keeps the most common bundles near the top across filter changes.
const volume = new Map<string, number>()
for (const {addon, orders} of snapshot.pairs) {
  volume.set(addon, (volume.get(addon) ?? 0) + orders)
}
export const addons = [...volume.keys()].sort((a,b) => volume.get(b)! - volume.get(a)!)

export function percent(value: number | null) {
  return value === null ? 'N/A' : (value * 100).toFixed(1) + '%'
}

export function summarize(year: string, country: string, windowDays: 30 | 60 | 90 | 180 = 90) {
  const included = (row: {country: string}) => country === 'All' || country === row.country
  const matches = (row: {country: string, year: string | number | null}) => included(row) && year === String(row.year)
  const totals = {sales: 0, orders: 0, buyers: 0, new_buyers: 0}
  for (const row of snapshot.model_totals.filter(matches)) {
    totals.sales += row.sales
    totals.orders += row.orders
    totals.buyers += row.buyers
    totals.new_buyers += row.new_buyers ?? 0
  }

  const first = snapshot.journeys.filter(row => included(row) && row.first_year === year)
  function cohort(kind: 'basket' | 'pair', key1: string, key2 = '') {
    const counts = {buyers: 0, came_back: 0, later_bike: 0, eligible: 0, back: 0, eligible90: 0, back90: 0}
    for (const row of first) {
      if (row.kind !== kind || row.key1 !== key1 || row.key2 !== key2) continue
      counts.buyers += row.buyers
      counts.came_back += row.came_back
      counts.later_bike += row.later_bike
      counts.eligible += row[`eligible${windowDays}`]
      counts.back += row[`back${windowDays}`]
      counts.eligible90 += row.eligible90
      counts.back90 += row.back90
    }
    return {...counts, rate: counts.eligible ? counts.back / counts.eligible : null}
  }

  const bikesInScope = snapshot.bike_orders.filter(matches)
  const pairs = snapshot.pairs.filter(matches)
  function cell(bike: string, addon: string) {
    const orders = bikesInScope.reduce((sum,r) => r.bike === bike ? sum + r.orders : sum, 0)
    const paired = pairs.reduce((sum,r) =>
      r.bike === bike && r.addon === addon ? sum + r.orders : sum, 0)
    const share = orders ? paired / orders : null
    return {bike, addon, orders, paired, share, group: cohort('pair', bike, addon)}
  }
  return {totals, cell, comparison: cohort('basket', 'Add-on only')}
}

export type Cohort = ReturnType<typeof summarize>['comparison']

