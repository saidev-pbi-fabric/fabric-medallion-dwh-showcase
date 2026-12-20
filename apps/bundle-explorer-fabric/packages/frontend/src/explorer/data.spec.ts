// Check the bundled snapshot with Vitest. After npm install, npm test reports parity.
import { expect, test } from 'vitest'
import { summarize, percent } from './data'
import snapshot from '../test/model-rows.fixture.json'

const all = summarize('2013', 'All')
test('all countries include 12,521 new buyers', () => {
  expect(all.totals.new_buyers).toBe(12521)
})
test('Touring orders with helmets round to 41.1%', () => {
  expect(percent(all.cell('Touring Bikes', 'Helmets').share)).toBe('41.1%')
})
test('first orders with Touring and helmets have no returning buyers', () => {
  expect(all.cell('Touring Bikes', 'Helmets').group).toMatchObject({buyers:304, came_back:0})
})
test('826 of 7,500 eligible add-on only buyers returned within 90 days', () => {
  expect(all.comparison).toMatchObject({back90: 826, eligible90: 7500})
  expect(percent(all.comparison.rate)).toBe('11.0%')
})
test('no later bike purchases among add-on only buyers', () => {
  expect(all.comparison).toMatchObject({buyers:8844, later_bike:0})
})
test('Australia filters totals and first baskets', () => {
  const au = summarize('2013', 'Australia')
  expect(au.totals).toEqual({sales:4338832,orders:4640,buyers:3532,new_buyers:1641})
  expect(au.comparison.back90).toBe(283)
})
test('missing bikes and empty cohorts have no rate', () => {
  const early = summarize('2011','All')
  expect(early.cell('Touring Bikes','Helmets').share).toBeNull()
  expect(early.cell('Road Bikes','Helmets').share).toBe(0)
  expect(percent(early.comparison.rate)).toBe('N/A')
})


test('2012 switches both the market and the pair', () => {
  const prior = summarize('2012', 'All')
  expect(prior.totals.new_buyers).toBe(3225)
  expect(prior.cell('Touring Bikes','Helmets').group.buyers).toBeGreaterThan(0)
  expect(prior.cell('Touring Bikes','Helmets').group.buyers).toBeLessThan(304)
})
test('the default share uses summed orders including countries with no pair', () => {
  expect(all.cell('Touring Bikes','Helmets')).toMatchObject({paired:885, orders:2154})
})

const windows = [30, 60, 90, 180] as const

test('every journey counts only eligible buyers and eligible returns', () => {
  expect(snapshot.meta.windows).toEqual(windows)
  for (const row of snapshot.journeys) {
    let previous = row.buyers
    for (const days of windows) {
      const eligible = row[`eligible${days}`]
      const back = row[`back${days}`]
      expect(eligible).toBeLessThanOrEqual(previous)
      expect(back).toBeGreaterThanOrEqual(0)
      expect(back).toBeLessThanOrEqual(eligible)
      previous = eligible
    }
  }
})

test('returns are nondecreasing except for the observed drop in Germany', () => {
  const drops = []
  for (const row of snapshot.journeys) {
    for (const [short, long] of [[30, 60], [60, 90], [90, 180]] as const) {
      const drop = row[`back${short}`] - row[`back${long}`]
      expect(drop).toBeLessThanOrEqual(row[`eligible${short}`] - row[`eligible${long}`])
      if (drop > 0) drops.push([row.first_year, row.country, row.kind, row.key1, short, long, drop])
    }
  }
  // The eligible population shrinks from 737 to 660, and returns fall from 4 to 3.
  expect(drops).toEqual([['2013', 'Germany', 'basket', 'Add-on only', 60, 90, 1]])
})

test('180 days through January 28 includes August 1, 2013 and excludes August 2 onward', () => {
  // Independent first-date counts: 7,011 through July 31 and 37 on August 1.
  const baskets = snapshot.journeys.filter(row => row.first_year === '2013' && row.kind === 'basket')
  expect(baskets.reduce((sum, row) => sum + row.eligible180, 0)).toBe(7011 + 37)
  for (const row of snapshot.journeys.filter(row => row.first_year === '2014')) {
    expect(row.eligible180).toBe(0)
  }
})

test('90 days stays the default for add-on only buyers', () => {
  expect(all.comparison).toEqual(summarize('2013', 'All', 90).comparison)
  expect(all.comparison).toMatchObject({back: 826, eligible: 7500, rate: 826 / 7500})
})

test.each([
  [30, 356, 8805],
  [60, 605, 8153],
  [180, 1069, 5284],
] as const)('%i days uses the selected counts and keeps the 90 day totals', (days, back, eligible) => {
  const result = summarize('2013', 'All', days)
  expect(result.comparison).toMatchObject({back, eligible, rate: back / eligible, back90: 826, eligible90: 7500})
  expect(result.cell('Touring Bikes', 'Helmets').group.eligible).toBe(
    snapshot.journeys.filter(row => row.first_year === '2013' && row.kind === 'pair' &&
      row.key1 === 'Touring Bikes' && row.key2 === 'Helmets')
      .reduce((sum, row) => sum + row[`eligible${days}`], 0))
})


