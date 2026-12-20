// Draw linked bundle views. After npm install, npm run dev opens the local explorer.
import { select, scaleLinear, arc, easeCubicOut, interpolateNumber, sum } from 'd3'
import { addons, bikes, countries, cutoff, percent, summarize, type Cohort } from './data'
import 'd3-transition' // adds .transition() and .interrupt(); d3 alone is tree-shaken away
import { layout } from './flow'
import { funnel, type WindowDays } from './funnel'
import './style.css'
import { setupDecisions } from './drawer'

const year = document.querySelector<HTMLSelectElement>('[name=year]')!
const country = document.querySelector<HTMLSelectElement>('[name=country]')!
const compare = document.querySelector<HTMLInputElement>('[type=checkbox]')!
const number = (value: number) => value.toLocaleString('en-US')
const short = (bike: string) => bike.replace(' Bikes', '')
const intensity = scaleLinear().domain([0, 0.5]).range([0, 100]).clamp(true)
const reduced = matchMedia('(prefers-reduced-motion: reduce)')
const colors = ['#557393','#438078','#806b93']
let windowDays: WindowDays = 90
const windows: WindowDays[] = [30, 60, 90, 180]
const arrows = new Map([['ArrowLeft',-1], ['ArrowUp',-1], ['ArrowRight',1], ['ArrowDown',1]])
const picker = select('[role=radiogroup]').selectAll<HTMLButtonElement,WindowDays>('button')
  .data(windows).join('button').attr('role','radio').text(d => d+' days')
  .on('click',(_,days) => {
    if (days === windowDays) return
    windowDays = days
    markWindow()
    data = summarize(year.value,country.value,windowDays)
    roll = true
    drawReturns()
    roll = false
  })
  .on('keydown',(event,days) => {
    const offset = arrows.get(event.key)
    if (!offset) return
    event.preventDefault()
    const next = picker.nodes()[(windows.indexOf(days)+offset+windows.length)%windows.length]
    next.focus()
    next.click()
  })

function markWindow() {
  picker.attr('aria-checked',d => String(d === windowDays)).attr('tabindex',d => d === windowDays ? 0 : -1)
}
markWindow()
select('.types').selectAll('span').data(bikes).join('span')
  .style('--chip',(_,i) => colors[i]).text(short)
select<HTMLButtonElement,unknown>('aside button').on('click',function() {
  const open = this.getAttribute('aria-expanded') !== 'true'
  select(this).attr('aria-expanded',String(open)).text(open ? 'Hide' : 'Show')
  select('.note').property('hidden',!open)
})
select('.note p').text(`Rate = came back / full follow-up. Buyers whose first order was too close to the end of the data (${cutoff}) are left out so the rate is fair.`)
let bike = 'Touring Bikes'
let addon = 'Helmets'
type Pair = ReturnType<ReturnType<typeof summarize>['cell']>
const active = (d: Pair) => d.bike === bike && d.addon === addon
const label = (d: Pair) => `${d.bike} + ${d.addon}, ${percent(d.share)}`
const tip = select<HTMLElement,unknown>('.tip')
const hideTip = () => tip.property('hidden',true)

select(country).selectAll('option').data(countries).join('option').text(d => d)
select('footer').text(`Sample dataset ending ${cutoff}. A later order means an order on a later date. Add-ons include accessories and clothing.`)

const tabs = Array.from(document.querySelectorAll<HTMLButtonElement>('[role=tab]'))
for (const tab of tabs) {
  tab.onclick = () => {
    resumeDots()
    hideTip()
    for (const t of tabs) {
      t.tabIndex = t === tab ? 0 : -1
      t.setAttribute('aria-selected',String(t === tab))
      document.getElementById(t.getAttribute('aria-controls')!)!.hidden = t !== tab
    }
  }
  tab.onkeydown = e => {
    if (!['ArrowLeft','ArrowRight','Home','End'].includes(e.key)) return
    e.preventDefault()
    const next = e.key === 'Home' ? tabs[0] : e.key === 'End' ? tabs[1] : tabs.find(t => t !== tab)!
    next.focus()
    next.click()
  }
}

function choose(d: Pair) {
  if (active(d)) return
  bike = d.bike
  addon = d.addon
  hideTip()
  highlight()
  drawReturns(true)
}

type Ribbon = ReturnType<typeof layout>['ribbons'][number]
function highlight() {
  select('tbody').selectAll<HTMLButtonElement,Pair>('button').attr('aria-pressed',d => String(active(d)))
  const paths = select('.links').selectAll<SVGPathElement,Ribbon>('path')
    .attr('aria-pressed',d => String(active(d))).interrupt('selection')
  const focused = document.activeElement
  const selected = paths.filter(active).raise().node()
  tagCenter = Number(selected?.dataset.center)
  const tag = select('.pair-label')
  tag.selectAll('*').remove()
  if (selected) {
    tag.append('rect').attr('width',102).attr('height',24).attr('rx',6)
    tag.append('text').attr('x',51).attr('y',16).attr('text-anchor','middle').text(number(data.cell(bike,addon).paired)+' orders')
    tag.attr('transform','translate(269,'+(Number(selected.dataset.center)-12)+')')
  }
  const top = addons.map(a => data.cell(bike,a)).filter(d => d.paired)
    .sort((a,b) => b.paired-a.paired).slice(0,3)
  select('.ranking h3').text('Top add-ons for this bike · '+short(bike)+(top.length ? '' : ' (no pairs)'))
  const ranks = select('.ranking div').selectAll('button').data(top).join('button')
    .on('click',(_,d) => choose(d))
  ranks.text((d,i) => (i+1)+'. '+d.addon)
  ranks.append('span').text(d => percent(d.share)+' · '+number(d.paired)+' orders')
  if (focused instanceof SVGPathElement && document.activeElement !== focused) focused.focus()
  const fill = (d: Ribbon) => active(d) ? 'var(--brand)' : colors[d.source]
  paths.attr('fill',fill)
  const opacity = (d: Ribbon) => active(d) ? 1 : .48
  if (reduced.matches) paths.attr('fill-opacity',opacity)
  else paths.transition('selection').duration(300).ease(easeCubicOut)
    .attr('fill-opacity',opacity)
}

// Sample the cubic centerlines once per filter change. Only the dots repaint.
const canvas = document.querySelector('canvas')!
const ctx = canvas.getContext('2d')!
ctx.translate(-118,0)
let timer = 0
let resumeDots = ()=>{}
let tagCenter = NaN
document.querySelectorAll('dialog').forEach(d=>d.addEventListener('close',()=>resumeDots()))
let hovered: Ribbon | undefined
function drawFlow(first: boolean) {
  clearTimeout(timer)
  ctx.clearRect(118,0,404,406)
  hovered = undefined
  const { left, right, ribbons } = layout(data.cell)
  // A bike order can feed several links. Space their centers across its node,
  // keeping the same pixels per pairing at both ends of every ribbon.
  const unit = 256 / (sum(left,d => d.height) || 1)
  const scale = Math.min(180 / (sum(right,d => d.height) || 1),
    ...left.filter(d => d.outgoing).map(d => unit*d.height/d.outgoing))
  let y = 52
  const sources = left.map((d,i) => {
    const height = unit*d.height
    const node = { ...d, y, size:height, color:colors[i], left:true }
    y += height+38
    return node
  })
  const gap = (368 - sum(right,d => scale*d.height))/right.length
  y = 32
  const targets = right.map(d => {
    const size = scale*d.height
    const node = {...d, y:y+gap/2, size, color:'#575763', left:false}
    y += size+gap
    return node
  })
  const nodes = select('.nodes').selectAll('g').data([...sources,...targets]).join('g')
  nodes.each(function(d) {
    const node = select(this)
    const rect = node.selectAll('rect').data([d]).join('rect')
      .attr('x',d.left ? 110 : 522).attr('width',8).attr('rx',2).attr('fill',d.color).interrupt()
    rect.attr('y',d.y).attr('height',d.size)
    if (!reduced.matches) {
      const element = rect.node() as SVGRectElement
      element.getAnimations().forEach(a=>a.cancel())
      element.animate([{transform:'scaleY(.2)'},{transform:'scaleY(1)'}],{duration:300,easing:'ease-out'})
    }
    const center = d.y+d.size/2
    node.selectAll('text').data([short(d.name),number(d.height)+(d.left ? "" : " orders")]).join('text')
      .attr('class',(_,i) => i ? 'count' : d.left ? 'bike' : null)
      .attr('x',(_,i) => d.left ? 98 : i ? 770 : 541)
      .attr('text-anchor',(_,i) => d.left || i ? 'end' : 'start')
      .attr('y',(_,i) => center+(d.left ? i ? 15 : -3 : 4)).text(t => t)
  })
  function path(d: Ribbon, progress = 1) {
    const source = sources[d.source]
    const w = d.width*scale
    const a = source.y+(source.size-w)*d.start/((source.outgoing-d.width) || 1)
    const b = targets[d.target].y+d.end*scale
    const x = 118+404*progress
    return `M118,${a} C${118+210*progress},${a} ${x-210*progress},${b} ${x},${b} v${w} C${x-210*progress},${b+w} ${118+210*progress},${a+w} 118,${a+w}Z`
  }
  // Keep the complete shape visible while the foreground draws in.
  const guide = select('.guide').selectAll('path').data(first && !reduced.matches ? ribbons : [])
    .join('path').attr('d',d=>path(d)).attr('fill',d=>colors[d.source]).attr('opacity',.2)
  guide.transition().delay(480).duration(150).attr('opacity',0).remove()
  const links = select('.links').selectAll<SVGPathElement,Ribbon>('path')
    .data(ribbons,d => d.bike+d.addon).join(
      enter => enter.append('path').attr('d',d => path(d,0)).attr('fill',d => colors[d.source]),
      update => update,
      exit => exit.remove()
    ).attr('role','button').attr('tabindex',0).attr('aria-label',label)
    .attr('data-center',d => {
      const s = sources[d.source], w = d.width*scale
      return (s.y+(s.size-w)*d.start/((s.outgoing-d.width)||1)+targets[d.target].y+d.end*scale+w)/2
    })
    .on('click',(_,d) => choose(d))
    .on('keydown',(e,d) => {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); choose(d) }
      if (e.key === 'Escape') hideTip()
    })
    .on('pointerenter pointermove focus',(e,d) => {
      hovered = d
      const box = (e.currentTarget as SVGPathElement).getBoundingClientRect()
      tip.text(`${label(d)} (${number(d.paired)} of ${number(d.orders)} orders with this bike)`).property('hidden',false)
      const width = tip.node()!.getBoundingClientRect().width
      tip.style('left',Math.max(0,Math.min(innerWidth-width-6,('clientX' in e ? e.clientX : box.left)+12))+'px')
        .style('top',Math.max(4,('clientY' in e ? e.clientY : box.top)-46)+'px')
    }).on('pointerleave blur',()=>{hovered=undefined; hideTip()}).interrupt()
  if (reduced.matches) links.attr('d',d => path(d))
  else links.transition().delay(d => (first ? 165 : 0)+d.source*22)
    .duration(380).ease(easeCubicOut).attr('d',d => path(d))
  if (!reduced.matches && ribbons.length) {
    const peak = Math.max(1,...ribbons.map(d=>d.paired))
    const tracks = ribbons.map((d,index)=>{
      const s = sources[d.source], w = d.width*scale
      const a = s.y+(s.size-w)*d.start/((s.outgoing-d.width)||1)+w/2
      const b = targets[d.target].y+d.end*scale+w/2
      const points = Array.from({length:400},(_,i)=>{
        const t = i/400, u = 1-t
        return [118*u**3+984*u*u*t+936*u*t*t+522*t**3,a+(b-a)*t*t*(3-2*t)]
      })
      return {d,points,offset:index*37%100,speed:1+2*Math.sqrt(d.paired/peak)}
    })
    function tick() {
      if (document.hidden || !canvas.offsetWidth || document.querySelector("dialog[open]")) return
      ctx.clearRect(118,0,404,406)
      ctx.fillStyle = '#ffffffce'
      ctx.beginPath()
      for (const track of tracks) {
        if (!hovered || hovered===track.d) track.offset=(track.offset+track.speed)%100
        // Paused tracks keep their last positions.
        for (let i=Math.floor(track.offset);i<400;i+=100) {
          const [x,y] = track.points[i]
          if (x>=269 && x<=371 && Math.abs(y-tagCenter)<14) continue
          ctx.moveTo(x+1.35,y)
          ctx.arc(x,y,1.35,0,2*Math.PI)
        }
      }
      ctx.fill()
      timer = window.setTimeout(tick,140)
    }
    const resume = ()=>{clearTimeout(timer);timer=window.setTimeout(tick,140)}
    document.onvisibilitychange = resume
    resumeDots = resume
    timer = window.setTimeout(tick,650)
  } else {
    document.onvisibilitychange = null
    resumeDots = ()=>{}
  }
  select('#flow small').text(ribbons.length
    ? 'One bike order can include several add-ons. Each side has its own scale.'
    : 'No paired orders in this selection. Open Grid to see all shares.')
}

const ring = arc().innerRadius(61).outerRadius(71).startAngle(0)
const sweep = (rate: number) => ring({innerRadius:61,outerRadius:71,startAngle:0,endAngle:2*Math.PI*rate})!

let roll = false
function drawGroup(article: HTMLElement, name: string, group: Cohort, detail: string) {
  const view = select(article)
  view.selectAll('h3').data([name]).join('h3').text(name)
  view.selectAll('p.detail').data([detail]).join('p').attr('class','detail').text(detail)
  const fair = view.selectAll('.fair').data([group]).join('div').attr('class','fair')
  const svg = fair.selectAll('svg').data([group]).join('svg')
    .attr('viewBox','-72 -72 144 144').attr('aria-hidden','true')
  svg.selectAll('.track').data([1]).join('path').attr('class','track').attr('d',sweep(1))
  const center = fair.selectAll('div').data([group]).join('div')
  const value = center.selectAll('strong').data([group]).join('strong')
  center.selectAll('span').data([group]).join('span').text(`Back in ${windowDays} days`)
  const line = view.selectAll('p.eligible').data([group]).join('p').attr('class','eligible')
  const rate = svg.selectAll<SVGPathElement,number>('.rate').data([group.rate ?? 0])
    .join('path').attr('class','rate').interrupt()
  const path = rate.node()!
  const angle = interpolateNumber(Number(path.dataset.rate ?? 0),group.rate ?? 0)
  const eligible = interpolateNumber(Number(path.dataset.eligible ?? 0),group.eligible)
  const back = interpolateNumber(Number(path.dataset.back ?? 0),group.back)
  const rollNumbers = roll
  const dot = svg.selectAll('circle').data([group]).join('circle').attr('r',4)
  function update(t: number) {
    const total = rollNumbers ? Math.round(eligible(t)) : group.eligible
    const count = rollNumbers ? Math.round(back(t)) : group.back
    path.dataset.rate = String(angle(t))
    path.dataset.eligible = String(total)
    path.dataset.back = String(count)
    rate.attr('d',sweep(angle(t)))
    dot.attr('cx',66*Math.sin(2*Math.PI*angle(t))).attr('cy',-66*Math.cos(2*Math.PI*angle(t)))
      .attr('opacity',angle(t) ? 1 : 0)
    value.text(group.rate === null ? 'N/A' : percent(rollNumbers ? angle(t) : group.rate))
    line.text(!group.eligible ? group.buyers ? 'No buyers had full follow-up.' : 'No first-time buyers.'
      : `${number(count)} of ${number(total)} eligible buyers within ${windowDays} days. Full history includes later returns.` +
        (group.back ? '' : ' None returned in this window.'))
  }
  if (reduced.matches) update(1)
  else {
    update(0)
    rate.transition().duration(280).ease(easeCubicOut).tween('returns',() => update)
  }
}

function drawFunnel(group: Cohort) {
  const counts = funnel(group,windowDays,firstOrder())
  const rows = (['buyers','eligible','back'] as const).map(key => ({
    label: counts.labels[key], value: counts[key]
  }))
  drawBars(select<HTMLElement,unknown>('.funnel').node()!,rows,group.buyers)
  select('.funnel .stage:nth-child(2)').selectAll('small').data([counts]).join('small')
    .text(d => number(d.tooRecent)+' '+d.labels.tooRecent)
}

function drawHistory(article: HTMLElement, group: Cohort) {
  const view = select(article)
  view.selectAll('h4').data([group]).join('h4').text(`Full history through ${cutoff}`)
  const rows = [
    {label:'First-time buyers', value:group.buyers},
    {label:`Returned by ${cutoff}, any time after the first order`, value:group.came_back},
    {label:'Bought a bike later', value:group.later_bike}
  ]
  drawBars(article,rows,group.buyers)
  view.selectAll('small').data([group]).join('small').text(group.buyers
    ? `${number(group.buyers-group.came_back)} did not return by ${cutoff}.`
    : 'No first orders in this group.')
}

function drawBars(container: HTMLElement, rows: {label:string, value:number}[], buyers: number) {
  const stages = select(container).selectAll('div.stage').data(rows).join('div').attr('class','stage')
  stages.selectAll('span').data(d => [d]).join('span').text(d => d.label)
  const counts = stages.selectAll<HTMLElement,number>('b').data(d => [d.value]).join('b').interrupt()
  if (!roll || reduced.matches) counts.text(number)
  else counts.transition().duration(280).ease(easeCubicOut).textTween(countUp)
  stages.selectAll('svg').data(d => [d]).join('svg').attr('aria-hidden','true').attr('width','100%').attr('height',7)
    .selectAll('rect').data(d => [d]).join(enter => enter.append('rect').attr('transform','scale(0,1)')).attr('height',7)
    .attr('width','100%')
  const bars = stages.select<SVGRectElement>('rect').interrupt()
  const grow = (d: typeof rows[number]) => `scale(${d.value/(buyers || 1)},1)`
  if (reduced.matches) bars.attr('transform',grow)
  else bars.transition().duration(280).ease(easeCubicOut).attr('transform',grow)
}

function countUp(this: HTMLElement, target: number) {
  const value = interpolateNumber(Number(this.textContent?.replaceAll(',','')),target)
  return (t: number) => number(Math.round(value(t)))
}

let data: ReturnType<typeof summarize>
function firstOrder() {
  return 'Buyers whose first order included a '+short(bike)+' bike and '+(addon === 'Helmets' ? 'helmet' : addon.toLowerCase())
}
function drawReturns(changed = false) {
  const pair = data.cell(bike,addon)
  select('.scope').text(`First orders in ${year.value} · ${country.value === 'All' ? 'All countries' : country.value}`)
  const groups = [{
    name: short(bike)+' + '+addon,
    group: pair.group,
    detail: firstOrder()+'. '+(pair.orders ? `${number(pair.paired)} of ${number(pair.orders)} ${short(bike)} orders with this add-on` : `No ${short(bike)} orders in this selection.`)
  }]
  if (compare.checked) groups.push({name:'Add-on only', group:data.comparison, detail:'First order had no bike'})
  select('aside h4').text(compare.checked ? 'How to read this · '+groups[0].name : 'How to read this')
  drawFunnel(pair.group)
  select('.history').selectAll<HTMLElement,unknown>('article').data(groups).join('article')
    .each(function(d) { drawHistory(this,d.group) })
  select('.ghost').remove()
  select('.flow').selectAll<HTMLElement,unknown>('article').data(groups).join('article')
    .each(function(d,i) {
      const view = select(this).interrupt().style('opacity',null).style('transform',null)
      if (changed && !i && !reduced.matches) {
        const ghost = view.clone(true).attr('class','ghost').attr('aria-hidden','true')
        ghost.transition().duration(300).ease(easeCubicOut).style('opacity',0).remove()
        view.style('opacity',0).style('transform','translateY(8px)')
          .transition().duration(350).ease(easeCubicOut).style('opacity',1).style('transform','translateY(0px)')
      }
      drawGroup(this,d.name,d.group,d.detail)
    })
}

function render(first = false) {
  hideTip()
  data = summarize(year.value,country.value,windowDays)
  const { totals,cell } = data
  const metrics = [
    ['Sales', totals.sales], ['Orders', totals.orders],
    ['Buyers', totals.buyers], ['New Buyers', totals.new_buyers]
  ] as const
  const strip = select('dl').selectAll('div').data(metrics).join('div')
  strip.selectAll('dt').data(d => [d[0]]).join('dt').text(d => d)
  const values = strip.selectAll<HTMLElement,number>('dd').data(d => [d[1]]).join('dd').interrupt()
  if (reduced.matches || first) values.text(number)
  else values.transition().duration(380).ease(easeCubicOut).textTween(countUp)
  const rows = select('tbody').selectAll('tr').data(addons).join('tr')
  rows.selectAll('th').data(d => [d]).join('th').attr('scope','row').text(d => d)
  rows.selectAll('td').data(a => bikes.map(b => cell(b,a))).join('td')
    .selectAll('button').data(d => [d]).join('button')
    .text(d => percent(d.share)).attr('aria-label',label)
    .style('--heat',d => intensity(d.share ?? 0)+'%')
    .classed('missing',d => d.share === null).on('click',(_,d) => choose(d))
  roll = !first
  drawFlow(first)
  highlight()
  drawReturns()
  roll = false
}
reduced.addEventListener('change',() => render(true))
for (const control of [year,country]) control.addEventListener('change',() => render())
compare.addEventListener('change',() => drawReturns())
render(true)
document.querySelector('main')!.setAttribute('aria-busy','false')
document.querySelector('.skeleton')!.remove()
setupDecisions(() => ({bike,addon,year:year.value,country:country.value,windowDays}), state => {
  bike = state.bike
  addon = state.addon
  windowDays = state.windowDays
  year.value = state.year
  country.value = state.country
  compare.checked = false
  markWindow()
  render(true)
})
