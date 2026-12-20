// Exercise offline decision rules and exports. Run npm test after npm install.
import { expect, test } from 'vitest'
import { summarize } from './data'
import { allowed, freeze, reopen, decisions, csv, summary, browserStore, type Role } from './decisions'

const manager = 'Category Manager', lead = 'Sales Lead', analyst = 'Analyst'
const filters = {bike:'Mountain Bikes',addon:'Helmets',country:'All',year:'2013',windowDays:90 as const}
const proposal = {action:'Test a helmet offer',expected:'Raise share',evidence:freeze(filters)}
function setup() {
  let raw: string | null = null
  const storage = {getItem:()=>raw,setItem:(_:string,v:string)=>{raw=v},removeItem:()=>{raw=null}}
  const store = browserStore(storage)
  store.add(manager,{kind:'pin',payload:proposal})
  return {store,storage}
}
for (const role of [manager,lead,analyst] as Role[]) {
  test(role+' pin rights',()=>expect(allowed(role,'pin')).toBe(role===manager))
  test(role+' evaluation rights',()=>{
    for (const kind of ['approve','reject'] as const) expect(allowed(role,kind)).toBe(role===lead)
  })
}
for (const kind of ['approve','reject'] as const) {
  test(kind+' needs a reason',()=>expect(()=>setup().store.add(lead,{kind,id:1,payload:' '})).toThrow())
}
test('comments must fit on one short line',()=>{
  const {store}=setup()
  for (const payload of ['a'.repeat(161),'a\nb','']) {
    expect(()=>store.add(analyst,{kind:'comment',id:1,payload})).toThrow()
  }
  store.add(analyst,{kind:'comment',id:1,payload:'a'.repeat(160)})
})
test('pin validates both fields',()=>{
  for (const patch of [{action:' '},{expected:'a'.repeat(161)}])
    expect(()=>setup().store.add(manager,{kind:'pin',payload:{...proposal,...patch}})).toThrow()
})
test('snapshot holds the selected counts and rates',()=>{
  const {paired,orders,share,group}=summarize('2013','All',90).cell(filters.bike,filters.addon)
  expect(proposal.evidence).toMatchObject({...filters,paired,orders,share,buyers:group.buyers,
    eligible:group.eligible,back:group.back,rate:group.rate})
  expect(reopen(proposal.evidence)).toEqual(filters)
})
test('history survives a new store in append order',()=>{
  const {store,storage}=setup()
  const first=store.list()
  store.add(analyst,{kind:'comment',id:1,payload:'Check volume'})
  store.add(lead,{kind:'approve',id:1,payload:'Good volume'})
  const events=browserStore(storage).list()
  expect(events[0]).toEqual(first[0])
  expect(events.map(e=>e.kind)).toEqual(['pin','comment','approve'])
  expect(decisions(events)[0].status).toBe('Approved')
  expect(()=>store.add(lead,{kind:'reject',id:1,payload:'Changed'})).toThrow()
})
test('store rejects unauthorized or missing targets',()=>{
  const {store}=setup()
  expect(()=>store.add(analyst,{kind:'approve',id:1,payload:'yes'})).toThrow()
  expect(()=>store.add(lead,{kind:'reject',id:3,payload:'no'})).toThrow()
})
test('only records persist and reset clears the demo',()=>{
  const {store,storage}=setup()
  expect(Object.keys(store.list()[0]).sort()).toEqual(['at','by','country','id','kind','payload','role'])
  store.reset()
  expect(storage.getItem()).toBeNull()
  expect(store.list()).toEqual([])
})
test('reopening an older pin ignores subsequent changes of filters',()=>{
  const view = {...filters}
  const snapshot = freeze(view)
  view.country='Australia'
  view.year='2012'
  expect(reopen(snapshot)).toEqual(filters)
})
test('a comment after rejection preserves the reason',()=>{
  const {store}=setup()
  store.add(lead,{kind:'reject',id:1,payload:'Small sample'})
  store.add(analyst,{kind:'comment',id:1,payload:'Check next year'})
  const [row]=decisions(store.list())
  expect(row.status).toBe('Rejected')
  expect(summary(row)).toContain('Small sample')
})
test('email and CSV include all frozen numbers',()=>{
  const rows=decisions(setup().store.list())
  for (const text of [summary(rows[0]),csv(rows)])
    for (const part of ['924','26.6%','189','102','3','2.9%','2014-01-28','Proposed']) expect(text).toContain(part)
})
test('spreadsheet formulas and quotes are escaped',()=>{
  const {store}=setup()
  store.add(manager,{kind:'pin',payload:{...proposal,action:'=1,"x"'}})
  expect(csv(decisions(store.list()))).toContain(`"'=1,""x"""`)
})

