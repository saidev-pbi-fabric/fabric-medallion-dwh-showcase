// Check the initial explorer shell with npm test after npm install.
import { test, expect } from 'vitest'
import shell from '../index.html?raw'

test('flow distinguishes all bike totals from selected orders', () => {
  expect(shell.includes('Orders with any bike type')).toBe(true)
})
test('initial shell marks unfinished figures as busy and provides a skeleton', () => {
  expect(shell.includes('<main aria-busy="true">')).toBe(true)
  expect(shell.includes('class="skeleton"')).toBe(true)
})
