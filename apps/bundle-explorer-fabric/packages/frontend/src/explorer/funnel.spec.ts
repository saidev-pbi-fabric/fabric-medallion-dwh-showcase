// Check funnel boundaries and snapshot counts with npm test after npm install.
import { expect, test } from 'vitest'
import { summarize } from './data'
import { funnel } from './funnel'

test('only buyers without full follow-up are too recent', () => {
  const group = { buyers: 10, eligible: 6, back: 1 }
  expect(funnel(group, 30).tooRecent).toBe(4)
  expect(funnel({...group, eligible: 11}, 30).tooRecent).toBe(0)
})

test('returns cannot exceed the number eligible', () => {
  expect(funnel({ buyers: 10, eligible: 0, back: 2 }, 180).back).toBe(0)
})

test('the 90 day funnel agrees with the original snapshot fields', () => {
  const {group} = summarize('2013', 'All', 90).cell('Mountain Bikes', 'Helmets')
  const result = funnel(group, 90)
  expect(result).toMatchObject({ buyers: group.buyers, eligible: group.eligible90,
    tooRecent: group.buyers - group.eligible90, back: group.back90 })
  expect(result).toMatchObject({ buyers: 189, eligible: 102, tooRecent: 87, back: 3 })
  expect(result.labels.back).toContain('90 days')
})

