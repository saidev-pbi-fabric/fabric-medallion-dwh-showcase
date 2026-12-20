// Lay out bundle flows in order units. After npm install, npm test checks widths and heights.
import { addons, bikes, type summarize } from './data'

type Cell = ReturnType<typeof summarize>['cell']

export function layout(cell: Cell) {
  const right = addons.map(name => ({name, height: 0}))
  const ribbons: (ReturnType<Cell> & {source:number, target:number, width:number, start:number, end:number})[] = []
  const left = bikes.map((name, source) => {
    let outgoing = 0
    const cells = addons.map(a => cell(name,a))
    for (const [target, pair] of cells.entries()) {
      if (!pair.paired) continue
      ribbons.push({...pair, source, target, width: pair.paired,
        start: outgoing, end: right[target].height})
      outgoing += pair.paired
      right[target].height += pair.paired
    }
    return {name, height: cells[0].orders, outgoing}
  })
  return {left, right, ribbons}
}


export const ribbonWidth = (orders: number, scale: number) => Math.max(3, orders * scale)

