// Check the initial explorer shell with npm test after npm install.
import { test, expect } from 'vitest'
import shell from './shell.html?raw'

test('flow distinguishes all bike totals from selected orders', () => {
  expect(shell.includes('Orders with any bike type')).toBe(true)
})
test('initial shell marks unfinished figures as busy and provides a skeleton', () => {
  expect(shell.includes('<main aria-busy="true">')).toBe(true)
  expect(shell.includes('class="skeleton"')).toBe(true)
})



test('window picker defaults to 180 and offers only 90 and 180', async () => {
  const source = (await import('./main.ts?raw')).default
  expect(source).toContain('let windowDays: WindowDays = 180')
  expect(source).toContain('const windows: WindowDays[] = [90, 180]')
})
test('help is closed and the drawer has an accessible title', () => {
  expect(shell).toContain('aria-expanded="false"')
  expect(shell).toContain('class="note" hidden')
  expect(shell).toContain('aria-labelledby="drawer-title"')
  expect(shell).toContain('id="drawer-title"')
})
test('evidence is in a full-width row below both views', () => {
  expect(shell).toContain('class="evidence-row"')
  expect(shell.indexOf('class="evidence-row"')).toBeGreaterThan(shell.indexOf('class="flow"'))
})
