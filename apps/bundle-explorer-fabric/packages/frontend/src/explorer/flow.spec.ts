// Verify flow geometry in order units. With dependencies installed, npm test reports conservation.
import { expect, test } from 'vitest'
import { addons, bikes, summarize } from './data'
import { layout } from './flow'

const { cell } = summarize('2013', 'All')
const flow = layout(cell)
const sum = (values: number[]) => values.reduce((a,b) => a+b, 0)

test('ribbon widths count each pairing once and fill each destination', () => {
  const paired = sum(bikes.flatMap(b => addons.map(a => cell(b,a).paired)))
  expect(sum(flow.ribbons.map(r => r.width))).toBe(paired)
  for (const node of flow.right) {
    expect(sum(flow.ribbons.filter(r => r.addon === node.name).map(r => r.width))).toBe(node.height)
  }
})

test('bike heights count each bike order once even with multiple add-ons', () => {
  expect(sum(flow.left.map(n => n.height))).toBe(sum(bikes.map(b => cell(b,'Helmets').orders)))
})

test('empty scope has no ribbons', () => {
  expect(layout(summarize('none','All').cell).ribbons).toEqual([])
})


test('thin ribbons remain visible while larger widths stay proportional', async () => {
  const { ribbonWidth } = await import('./flow')
  expect(ribbonWidth(1, 0.1)).toBe(3)
  expect(ribbonWidth(100, 0.1)).toBe(10)
  expect(ribbonWidth(200, 0.1)).toBe(20)
})
