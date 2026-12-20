// Record and export local proposals. After npm install, npm test checks rules and evidence.
import { summarize, cutoff, percent } from './data'
import type { WindowDays } from './funnel'

export const people = {'Category Manager':'Mira Cole','Sales Lead':'Theo West',Analyst:'Nia Bell'}
export type Role = keyof typeof people
export type Filters = {bike:string, addon:string, year:string, country:string, windowDays:WindowDays}

export function freeze(filters:Filters) {
  const {bike,addon,year,country,windowDays} = filters
  const {paired,orders,share,group:{buyers,eligible,back,rate}} = summarize(year,country,windowDays).cell(bike,addon)
  return Object.freeze({bike,addon,year,country,windowDays,paired,orders,share,buyers,eligible,back,rate,cutoff})
}
type Evidence = ReturnType<typeof freeze>
export function reopen({bike,addon,year,country,windowDays}:Evidence):Filters {
  return {bike,addon,year,country,windowDays}
}

type Proposal = {action:string,expected:string,evidence:Evidence}
export type Change = {kind:'pin',payload:Proposal} | {kind:'approve'|'reject'|'comment',id:number,payload:string}
export type Entry = Change & {id:number, country:string, by:string, at:string, role:Role}
export interface DecisionStore {
  list():Entry[]
  add(role:Role, change:Change):void | Promise<void>
}
export function allowed(role:Role,kind:Change['kind']) {
  if (kind==='comment') return Object.hasOwn(people,role)
  return role===(kind==='pin' ? 'Category Manager' : 'Sales Lead')
}

export type Decision = Proposal & {id:number, pin:Entry, review?:Entry, status:'Proposed'|'Approved'|'Rejected'}
export function decisions(events:Entry[]) {
  const rows = new Map<number,Decision>()
  for (const event of events) {
    const {id,kind} = event
    if (kind==='pin') rows.set(id,{id,...event.payload,pin:event,status:'Proposed'})
    else if (kind!=='comment') {
      const row = rows.get(id)!
      row.review = event
      row.status = kind==='approve' ? 'Approved' : 'Rejected'
    }
  }
  return [...rows.values()]
}

export function line(value:string) {
  if (!value.trim() || value.length>160 || /[\p{Cc}\p{Zl}\p{Zp}]/u.test(value))
    throw Error('Enter one line of 1 to 160 characters.')
  return value.trim()
}
export function browserStore(storage:Pick<Storage,'getItem'|'setItem'|'removeItem'>):DecisionStore & {reset():void} {
  const key = 'bundle-decisions-v1'
  function list():Entry[] {
    const records = JSON.parse(storage.getItem(key) ?? '[]')
    if (!Array.isArray(records)) throw Error('Cannot read saved decisions.')
    return records
  }
  return {list,reset:()=>storage.removeItem(key),add(role,change) {
    const events = list()
    const {kind} = change
    if (!allowed(role,kind)) throw Error('This role cannot perform that action.')
    const actor = {by:people[role],role,at:new Date().toISOString()}
    let entry:Entry
    if (kind==='pin') {
      const {action,expected,evidence} = change.payload
      entry = {...actor,kind,id:events.length+1,country:evidence.country,
        payload:{action:line(action),expected:line(expected),evidence}}
    } else {
      const row = decisions(events).find(d=>d.id===change.id)
      if (!row || (kind!=='comment' && row.review)) throw Error('This proposal is no longer available for review.')
      entry = {...actor,kind,id:row.id,country:row.evidence.country,payload:line(change.payload)}
    }
    storage.setItem(key,JSON.stringify([...events,entry]))
  }}
}

export function evidenceLine(e:Evidence) {
  return [e.bike+' + '+e.addon,e.year,e.country==='All'?'All countries':e.country,
    e.paired+' of '+e.orders+' orders ('+percent(e.share)+')',e.buyers+' first-time buyers',
    e.back+' of '+e.eligible+' eligible returned within '+e.windowDays+' days ('+percent(e.rate)+')',
    'Data through '+e.cutoff].join(' · ')
}
export const who = (entry:Entry) => entry.by+' ('+entry.role+') · '+new Date(entry.at).toLocaleString('en-US')
export function summary(d:Decision) {
  return [d.status+' | '+d.action,'Expected result: '+d.expected,evidenceLine(d.evidence),
    'Proposed by '+who(d.pin),...(d.review ? [d.status+' by '+who(d.review),String(d.review.payload)] : [])].join('\n')
}
export function csv(rows:Decision[]) {
  const header = ['Action','Expected result','Status','Proposed by','Role','When','Reviewed by','Review role',
    'Reviewed at','Reason','Bike','Add-on','Year','Country','Window days','Paired orders','Bike orders',
    'Share','First-time buyers','Eligible','Came back','Return rate','Data through']
  const quote = (v:unknown) => {
    const s = String(v ?? '')
    return '"' + (/^\s*[=+@-]/.test(s) ? "'" : '') + s.replaceAll('"','""') + '"'
  }
  return [header,...rows.map(({action,expected,status,pin,review,evidence:e})=>[
    action,expected,status,pin.by,pin.role,pin.at,review?.by,review?.role,review?.at,review?.payload,
    e.bike,e.addon,e.year,e.country,e.windowDays,e.paired,e.orders,percent(e.share),e.buyers,
    e.eligible,e.back,percent(e.rate),e.cutoff
  ])].map(row=>row.map(quote).join(',')).join('\r\n')
}


