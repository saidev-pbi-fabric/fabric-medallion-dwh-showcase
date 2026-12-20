// Connect the local decision log to native dialogs. Run npm run dev after npm install to review proposals.
import { allowed, csv, decisions, evidenceLine, freeze, people, reopen, summary,
  type Role, type Filters, type Decision, type DecisionStore, type Entry } from './decisions'
import { percent } from './data'

const get = <T extends HTMLElement=HTMLElement>(selector:string) => document.querySelector<T>(selector)!
const getMotion = () => matchMedia('(prefers-reduced-motion: reduce)')
const who = (entry:Entry) => entry.by.split('@')[0]+' · demo role (self-selected): '+entry.role+' · '+new Date(entry.at).toLocaleString('en-US')
function add<K extends keyof HTMLElementTagNameMap>(parent:HTMLElement,tag:K,text='') {
  const node = document.createElement(tag)
  node.textContent = text
  parent.append(node)
  return node
}
function button(parent:HTMLElement,text:string,click:()=>void) {
  const node = add(parent,'button',text)
  node.onclick = click
  return node
}

function flight(text:string) {
  const motion = getMotion()
  if (motion.matches) return
  const badge = get('.open b')
  const start = get('.pin').getBoundingClientRect()
  const end = badge.getBoundingClientRect()
  const card = add(document.body,'div',text)
  card.className = 'flight'
  card.style.left = start.x+(start.width-card.offsetWidth)/2+'px'
  card.style.top = start.y+'px'
  const dx = end.x+end.width/2-start.x-start.width/2
  const dy = end.y-start.y
  const animation = card.animate([{transform:'translateY(0)'},{transform:'translate(-32px,-65px) rotate(-4deg)',offset:.34},
    {transform:'translate('+dx+'px,'+dy+'px) scale(.12)',opacity:.4}],{duration:580,easing:'ease-in-out'})
  animation.oncancel = ()=>card.remove()
  animation.onfinish = ()=>{
    card.remove()
    if (!motion.matches) badge.animate([{transform:'scale(1)'},{transform:'scale(1.32)'},{transform:'scale(1)'}],220)
  }
}

export function setupDecisions(store:DecisionStore, current:()=>Filters, restore:(filters:Filters)=>void) {
  const motion = getMotion()
  const drawer = get<HTMLDialogElement>('.drawer')
  const editor = get<HTMLDialogElement>('.editor')
  const form = get<HTMLFormElement>('.editor form')
  const action = get<HTMLInputElement>('[name=action]')
  const expected = get<HTMLInputElement>('[name=expected]')
  const pin = get<HTMLButtonElement>('.pin')
  const role = ()=> get<HTMLSelectElement>('[name=role]').value as Role
  const status = get('.drawer [role=status]')
  let history = false
  function refresh() {
    pin.disabled = !allowed(role(),'pin')
    get('#restriction').textContent = pin.disabled ? 'Only the Category Manager can propose.' : ''
    get('.open b').textContent = '('+decisions(store.list()).length+')'
    get('.viewer').textContent = 'Demo persona: '+people[role()]+' · '+role()
  }
  function edit(kind:'pin'|'comment'|'approve'|'reject',row?:Decision,card?:HTMLElement) {
    const evidence = row?.evidence ?? freeze(current())
    const title = {pin:'Pin as proposal',comment:'Comment',approve:'Approve',reject:'Reject'}[kind]
    form.reset()
    get('#edit-title').textContent = title
    get('.editor p').textContent = row?.action ?? evidenceLine(evidence)
    get('.editor label span').textContent = kind==='pin' ? 'Action' : kind==='comment' ? 'Comment' : 'Reason'
    expected.closest('label')!.hidden = expected.disabled = kind!=='pin'
    get('.editor .solid').textContent = kind==='pin' ? 'Save proposal' : title
    const error = get('.editor [role=alert]')
    error.textContent = ''
    form.onsubmit = async event=>{
      event.preventDefault()
      const before = card?.getBoundingClientRect()
      try {
        if (kind==='pin') await store.add(role(),{kind,payload:{action:action.value,expected:expected.value,evidence}})
        else await store.add(role(),{kind,id:row!.id,payload:action.value})
      } catch (e) {
        error.textContent = e instanceof Error ? e.message.replace(/[\r\n]+/g, ' ').trim() : 'Could not save the decision.'
        return
      }
      editor.close()
      refresh()
      if (kind==='pin') flight(action.value)
      else {
        draw()
        const moved = get('[data-row="'+row!.id+'"]')
        moved.focus({preventScroll:true})
        if (before && !motion.matches && kind!=='comment') {
          const after = moved.getBoundingClientRect()
          moved.animate([{transform:'translate('+(before.x-after.x)+'px,'+(before.y-after.y)+'px)'},{transform:'none'}],
            {duration:320,easing:'ease-out'})
        }
        status.textContent = kind==='comment' ? 'Comment added to History.' : 'Decision saved.'
      }
    }
    editor.showModal()
    action.focus()
  }
  function draw() {
    const events = store.list()
    const rows = decisions(events)
    const content = get('.content')
    content.replaceChildren()
    status.textContent = ''
    get('.board').setAttribute('aria-current',String(!history))
    get('.log').setAttribute('aria-current',String(history))
    get<HTMLButtonElement>('.download').disabled = !rows.length
    if (!rows.length) {
      add(content,'p','Pin a proposal from Buyer returns to review the action and its evidence here.')
      if (history) return
    }
    if (history) {
      const list = add(content,'ol')
      for (const event of events.slice().reverse()) {
        const item = add(list,'li')
        const row = rows.find(d=>d.id===event.id)!
        const verb = {pin:'Proposed',approve:'Approved',reject:'Rejected',comment:'Commented'}[event.kind]
        add(item,'b',verb+' · '+row.action)
        add(item,'p',event.kind==='pin' ? row.expected+' · '+evidenceLine(row.evidence) : event.payload)
        add(item,'small',who(event))
      }
      return
    }
    const columns = add(content,'div')
    columns.className = 'columns'
    for (const stage of ['Proposed','Approved','Rejected']) {
      const column = add(columns,'div')
      const group = rows.filter(d=>d.status===stage)
      add(column,'h3',stage+' ('+group.length+')')
      if (!group.length) add(column,'p','None yet')
      for (const row of group) {
        const card = add(column,'div')
        card.className = 'proposal'
        card.dataset.row = String(row.id)
        card.tabIndex = -1
        add(card,'h4',row.action)
        add(card,'p','Expected result: '+row.expected)
        const e = row.evidence
        const evidence = add(card,'p')
        evidence.className = 'evidence'
        add(evidence,'span',e.bike+' + '+e.addon+' · '+e.year+' · '+(e.country==='All'?'All countries':e.country))
        add(evidence,'span',e.paired+' of '+e.orders+' orders ('+percent(e.share)+') · '+e.buyers+' first-time buyers')
        add(evidence,'span',e.back+' of '+e.eligible+' eligible returned within '+e.windowDays+' days ('+percent(e.rate)+') · Data through '+e.cutoff+(e.eligible<100?' · Small group: a lead, not proof.':''))
        add(card,'small','Proposed by '+who(row.pin))
        if (row.review) {
          add(card,'p',String(row.review.payload))
          add(card,'small',stage+' by '+who(row.review))
        } else {
          const review = add(card,'div')
          const disabled = !allowed(role(),'approve')
          button(review,'Approve',()=>edit('approve',row,card)).disabled = disabled
          button(review,'Reject',()=>edit('reject',row,card)).disabled = disabled
          if (disabled) add(card,'small','Only the Sales Lead can approve or reject.')
        }
        const tools = add(card,'div')
        button(tools,'Comment',()=>edit('comment',row,card))
        button(tools,'Copy summary',async ()=>{
          try {
            await navigator.clipboard.writeText(summary(row))
            status.textContent = 'Summary copied.'
          } catch {
            status.textContent = 'Allow clipboard access or copy the text below.'
            const text = add(status,'textarea')
            text.value = summary(row)
            text.select()
          }
        })
        button(tools,'Reopen in explorer',()=>{drawer.close(); restore(reopen(row.evidence))})
      }
    }
  }
  pin.onclick = ()=>edit('pin')
  get('.editor button').onclick = ()=>editor.close()
  get('.open').onclick = ()=>{history=false;refresh();draw();drawer.showModal();get<HTMLButtonElement>('.close').focus()}
  drawer.addEventListener('close',()=>get<HTMLButtonElement>('.open').focus())
  get('.close').onclick = ()=>drawer.close()
  get('.board').onclick = ()=>{history=false;draw()}
  get('.log').onclick = ()=>{history=true;draw()}

  get('.download').onclick = ()=>{
    const a = document.createElement('a')
    a.download = 'decisions.csv'
    a.href = URL.createObjectURL(new Blob([csv(decisions(store.list()))],{type:'text/csv;charset=utf-8'}))
    a.click()
    setTimeout(()=>URL.revokeObjectURL(a.href),1000)
  }
  get('[name=role]').onchange = refresh
  get('.theme').onclick = ()=>{
    const night = get('#explorer').dataset.theme!=='night'
    get('#explorer').dataset.theme = night ? 'night' : 'light'
    get('.theme').textContent = night ? 'Light' : 'Night'
  }
  motion.onchange = ()=>{
    if (motion.matches) document.getAnimations().forEach(animation=>animation.finish())
  }
  refresh()
}
