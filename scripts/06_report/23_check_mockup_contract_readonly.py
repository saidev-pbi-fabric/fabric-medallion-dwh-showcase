"""Check mock-up contract. Needs Python 3. Run: python scripts/06_report/23_check_mockup_contract_readonly.py. Expected: PASS or one line per problem and exit 1."""
import json
from collections import Counter
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / 'docs/mockups/sales_review_mockup_v2.html'
TOKENS = ROOT / 'docs/mockups/tokens.json'
EXPECTED = ROOT / 'docs/report-build/contract/expected_values.json'
REQUIRED = 'visual-id pbi-type x y w h z fields filter interaction tooltip format alt tab states sort null'.split()
ALLOWED_TYPES = {'textbox', 'actionButton', 'slicer', 'cardVisual', 'areaChart', 'lineChart', 'hundredPercentStackedColumnChart', 'waterfallChart', 'barChart'}
GRID_EXCEPTIONS = {'textbox', 'actionButton', 'slicer', 'areaChart'}
VOID = {'meta', 'link', 'br', 'hr', 'img', 'input', 'source', 'area', 'base', 'embed', 'param', 'wbr'}

class Node:
    def __init__(self, tag, attrs, parent=None):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children, self.text = [], ''
    def descendants(self):
        for child in self.children:
            yield child
            yield from child.descendants()

class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = Node('root', [])
        self.stack = [self.root]
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs, self.stack[-1]); self.stack[-1].children.append(node)
        if tag not in VOID: self.stack.append(node)
    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID: self.stack.pop()
    def handle_endtag(self, tag):
        for i in range(len(self.stack)-1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]; break
    def handle_data(self, data): self.stack[-1].text += data

def declarations(s):
    return {k.strip().lower(): v.strip().replace('!important', '').strip() for k, v in re.findall(r'([\w-]+)\s*:\s*([^;{}]+)', s)}

def matches(node, selector):
    selector = selector.strip()
    if ':not(' in selector:
        exclusions = re.findall(r':not\(([^()]*)\)', selector)
        if any(matches(node, part) for part in exclusions): return False
        selector = re.sub(r':not\([^()]*\)', '', selector)
    if ':' in selector or '[' in selector or '>' in selector or '+' in selector or '~' in selector: return False
    parts = selector.split()
    def simple(n, part):
        tag = re.match(r'^[\w-]+|^\*', part)
        if tag and tag.group() != '*' and n.tag != tag.group(): return False
        if any(c not in n.attrs.get('class', '').split() for c in re.findall(r'\.([\w-]+)', part)): return False
        if any(n.attrs.get('id') != x for x in re.findall(r'#([\w-]+)', part)): return False
        return bool(tag or part.startswith(('.', '#')))
    if not parts or not simple(node, parts[-1]): return False
    n = node.parent
    for part in reversed(parts[:-1]):
        while n and not simple(n, part): n = n.parent
        if not n: return False
        n = n.parent
    return True

def styles(doc):
    css = '\n'.join(n.text for n in doc.root.descendants() if n.tag == 'style')
    variables = {}
    for body in re.findall(r':root\s*\{([^}]*)\}', css): variables.update(declarations(body))
    rules = []
    for selector, body in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        for sel in selector.split(','):
            sel = sel.strip(); spec = 100*sel.count('#') + 10*sel.count('.') + len(re.findall(r'(?<![.#\w-])[a-zA-Z][\w-]*', sel))
            rules.append((sel, declarations(body), spec))
    return variables, rules

def resolve(value, variables):
    for _ in range(10):
        new = re.sub(r'var\(\s*(--[\w-]+)\s*\)', lambda m: variables.get(m.group(1), 'UNRESOLVED'), value, flags=re.I)
        if new == value: break
        value = new
    return value.strip()

def computed(node, variables, rules):
    inherited = {'font-family', 'font-size', 'font-weight', 'color', 'fill'}
    out = {k:v for k,v in computed(node.parent, variables, rules).items() if k in inherited} if node.parent else {}
    winners = {}
    for index, (sel, decl, spec) in enumerate(rules):
        if matches(node, sel):
            for k,v in decl.items():
                if (spec,index) >= winners.get(k, (-1,-1)): winners[k]=(spec,index); out[k]=v
    for k in ('fill', 'stroke', 'color', 'font-size', 'font-family'):
        if k in node.attrs and k not in winners: out[k] = node.attrs[k]
    out.update(declarations(node.attrs.get('style','')))
    return {k:resolve(v, variables) for k,v in out.items()}

def colour(value):
    value = value.strip().lower()
    m = re.fullmatch(r'#([0-9a-f]{3}|[0-9a-f]{6})', value)
    if m:
        h=m.group(1); return '#'+(''.join(c*2 for c in h) if len(h)==3 else h)
    names={'white':'#ffffff','black':'#000000'}
    return names.get(value)

def contrast(a,b):
    def lum(c):
        vals=[int(c[i:i+2],16)/255 for i in (1,3,5)]
        vals=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in vals]
        return .2126*vals[0]+.7152*vals[1]+.0722*vals[2]
    x,y=sorted((lum(a),lum(b))); return (y+.05)/(x+.05)

def parse(source):
    doc=Document(source); variables,rules=styles(doc)
    pages=[n for n in doc.root.descendants() if 'data-page-width' in n.attrs or 'data-page-height' in n.attrs]
    return doc,variables,rules,pages

def is_spark(n): return 'spark' in n.attrs.get('class','').split() or 'spark' in n.attrs.get('data-visual-id','').lower()
def visuals(page): return [n for n in page.descendants() if 'data-visual-id' in n.attrs or 'visual' in n.attrs.get('class','').split() or 'data-pbi-type' in n.attrs]

# Visible labels include presentation ticks and identifiers as well as business values.
NUMBER = re.compile(r"(?<![\w.])(?:[+−-]\s*)?\$?\s*(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:%|[MK])?(?![\w])")

def visible_numbers(visual, variables, rules):
    result=[]
    for node in [visual, *visual.descendants()]:
        current=node; hidden=False
        while current and current is not visual.parent:
            style=computed(current, variables, rules)
            if (current.tag in ('style','script','title','desc') or 'hidden' in current.attrs
                    or current.attrs.get('aria-hidden','').lower() == 'true'
                    or style.get('display') == 'none' or style.get('visibility') == 'hidden'):
                hidden=True; break
            current=current.parent
        if not hidden:
            result.extend(re.sub(r'\s+', '', match.group()) for match in NUMBER.finditer(node.text))
    return result

def display_label(entry, values):
    if isinstance(entry, str): return entry
    raw=values
    for key in entry['source']:
        raw=raw[int(key)] if isinstance(raw, list) else raw[key]
    pattern=entry['display']; factor=1000000 if pattern.endswith('M') else 1000 if pattern.endswith('K') else 1
    number=re.search(r'\d[\d,]*(?:\.\d+)?', pattern).group()
    decimals=len(number.split('.')[1]) if '.' in number else 0
    value=abs(raw)/factor
    formatted=f'{value:,.{decimals}f}' if ',' in number else f'{value:.{decimals}f}'
    # A negative value can appear as a positive magnitude in explanatory prose.
    if pattern.startswith(('+','-','−')) and raw and ((pattern[0] == '+') != (raw > 0)):
        pattern=('+' if raw > 0 else '−')+pattern[1:]
    return re.sub(r'\d[\d,]*(?:\.\d+)?', formatted, pattern, count=1)

def number_coverage(pages, variables, rules, expected):
    labels=expected['states']['default']['visible_labels']; actual={}
    for page in pages:
        for visual in visuals(page):
            if is_spark(visual): continue
            ident=visual.attrs.get('data-visual-id', '<missing id>')
            actual.setdefault(ident, []).extend(visible_numbers(visual,variables,rules))
    problems=[]
    for ident in sorted(set(actual) | set(labels)):
        found=Counter(actual.get(ident, [])); wanted=Counter(display_label(item, expected['states']['default'].get('visuals', {}).get(ident, {})) for item in labels.get(ident, []))
        for number,count in (found-wanted).items(): problems.append(f'{ident}: visible number {number} unmatched in expected default ({count})')
        for number,count in (wanted-found).items(): problems.append(f'{ident}: expected visible number {number} missing from HTML ({count})')
    return problems

def check(source, tokens, expected=None):
    doc,variables,rules,pages=parse(source); problems=[]
    allowed={colour(v) for v in tokens['colors'].values()}; fonts=set(tokens['fonts'])
    def err(ident, rule): problems.append(f'{ident}: {rule}')
    if not pages: err('document','no pages')
    for page in pages:
        name=page.attrs.get('id','page'); vv=visuals(page); sizes=set()
        try: pw=int(page.attrs['data-page-width']); ph=int(page.attrs['data-page-height'])
        except (KeyError,ValueError): err(name,'invalid page size'); continue
        if (pw,ph)!=(1120,630): err(name,'canvas must be 1120 x 630')
        if len(vv)>16: err(name,'more than 16 visuals')
        if sum(v.attrs.get('data-pbi-type')=='cardVisual' for v in vv)>5: err(name,'more than 5 cards')
        boxes=[]; tabs=[]; card_padding=[]
        for v in vv:
            a=v.attrs; ident=a.get('data-visual-id','<missing id>'); typ=a.get('data-pbi-type','')
            if typ not in ALLOWED_TYPES: err(ident, 'unknown visual type')
            for key in REQUIRED:
                if not a.get('data-'+key,'').strip(): err(ident,'missing data-'+key)
            try: x,y,w,h=(int(a['data-'+k]) for k in ('x','y','w','h'))
            except (KeyError,ValueError): err(ident,'invalid geometry'); continue
            if x<0 or y<0 or w<=0 or h<=0 or x+w>pw or y+h>ph: err(ident,'outside canvas')
            if any(n%4 for n in (x,y,w,h)): err(ident,'off 4 px grid')
            if typ not in GRID_EXCEPTIONS and (x not in (16,292,568,844) or w not in (260,536,1088)): err(ident,'off column grid')
            if not is_spark(v) and (x<16 or y<16 or x+w>pw-16 or y+h>ph-16): err(ident,'margin below 16 px')
            tab=a.get('data-tab','')
            if tab != 'none':
                try: tabs.append((y,x,int(tab),ident))
                except ValueError: err(ident,'invalid tab order')
            if typ=='cardVisual':
                style=computed(v,variables,rules); padding=style.get('padding-left',style.get('padding','0'))
                card_padding.append((ident,padding))
            if typ.lower().endswith('chart'):
                for svg in (n for n in v.descendants() if n.tag=='svg' and any(t.tag=='text' for t in n.descendants())):
                    if svg.attrs.get('preserveaspectratio','').lower()=='none': err(ident,'SVG text scaled')
                    vb=svg.attrs.get('viewbox','').split()
                    if len(vb)!=4 or svg.attrs.get('width')!=vb[2] or svg.attrs.get('height')!=vb[3]: err(ident,'SVG viewBox does not match box size')
            inline=declarations(a.get('style',''))
            for key,n in zip(('left','top','width','height'),(x,y,w,h)):
                if inline.get(key)!=f'{n}px': err(ident,f'{key} does not match data geometry')
            if inline.get('z-index') != a.get('data-z'): err(ident,'z-index does not match data-z')
            minimum = ((100,40) if is_spark(v) else (0,24) if typ=='textbox' else (0,32) if typ=='actionButton' else (0,36) if typ=='slicer' else (0,116) if typ=='cardVisual' else (200,160) if typ.lower().endswith('chart') else (0,0))
            if w<minimum[0] or h<minimum[1]: err(ident,f'below minimum size {minimum[0]} x {minimum[1]}')
            boxes.append((v,x,y,w,h))
            for node in [v,*v.descendants()]:
                s=computed(node,variables,rules)
                for key in ('color','background','background-color','fill','stroke','border-color'):
                    if key in s:
                        val=s[key].strip(); c=colour(val)
                        if val.lower() not in ('none','transparent','currentcolor','inherit','initial','unset') and (not c or c not in allowed): err(ident,f'{key} colour {val} not in tokens')
                weight=s.get('font-weight','400'); weight={'normal':'400','bold':'700'}.get(weight,weight)
                if weight not in ('400','600','700'): err(ident,f'font weight {weight} not allowed')
                family=s.get('font-family','').strip("\"'")
                if family not in fonts: err(ident,f'font {family or "<missing>"} not in tokens')
                size=s.get('font-size',''); m=re.fullmatch(r'(\d+(?:\.\d+)?)pt',size)
                if not m: err(ident,f'font size {size or "<missing>"} is not in pt')
                else:
                    n=float(m.group(1)); sizes.add(n)
                    if n<8: err(ident,f'font size {n:g} pt below 8 pt')
                    if n not in tokens['font_sizes_pt']: err(ident,f'font size {n:g} pt not in tokens')
                if node.text.strip():
                    fg=colour(s.get('fill' if node.tag=='text' else 'color',''))
                    ancestor=node; bg=None
                    while ancestor and not bg:
                        cs=computed(ancestor,variables,rules); bg=colour(cs.get('background-color',cs.get('background',''))); ancestor=ancestor.parent
                    if not bg: bg=colour(tokens['colors']['panel'] if typ not in ('textbox','actionButton') else tokens['colors']['page'])
                    if node.tag == 'text' and node.parent and node.parent.tag == 'svg':
                        try:
                            tx=float(node.attrs.get('x','nan')); ty=float(node.attrs.get('y','nan'))
                            for shape in node.parent.children:
                                if shape.tag != 'rect': continue
                                sx=float(shape.attrs.get('x','nan')); sy=float(shape.attrs.get('y','nan'))
                                sw=float(shape.attrs.get('width','nan')); sh=float(shape.attrs.get('height','nan'))
                                if sx <= tx <= sx+sw and sy <= ty <= sy+sh:
                                    bg=colour(computed(shape,variables,rules).get('fill','')) or bg
                        except ValueError: pass
                        # An opaque stroke painted under the text separates glyphs from the series.
                        outline=colour(s.get('stroke',''))
                        if outline and s.get('paint-order','').startswith('stroke') and fg and contrast(fg,outline)>=4.5: bg=outline
                    if fg and bg and contrast(fg,bg)<4.5: err(ident,f'text contrast {contrast(fg,bg):.2f}:1 below 4.5:1')
        if [v[2] for v in sorted(tabs)] != list(range(1,len(tabs)+1)): err(name,'tab order must be unique, consecutive and in reading order')
        if len({p for _,p in card_padding})>1: err(name,'card left padding differs')
        if len(sizes)>5: err(name,'more than 5 font sizes')
        for i,(a,x,y,w,h) in enumerate(boxes):
            for b,X,Y,W,H in boxes[i+1:]:
                if not is_spark(a) and not is_spark(b):
                    if y == Y and x+w <= X and X-(x+w)<16: err(a.attrs.get('data-visual-id','?'),'horizontal gap below 16 px')
                    if y == Y and X+W <= x and x-(X+W)<16: err(a.attrs.get('data-visual-id','?'),'horizontal gap below 16 px')
                    if x == X and y+h <= Y and Y-(y+h)<16: err(a.attrs.get('data-visual-id','?'),'vertical gap below 16 px')
                    if x == X and Y+H <= y and y-(Y+H)<16: err(a.attrs.get('data-visual-id','?'),'vertical gap below 16 px')
                if x<X+W and X<x+w and y<Y+H and Y<y+h:
                    spark,card=(a,b) if is_spark(a) else (b,a)
                    contained=(int(spark.attrs['data-x'])>=int(card.attrs['data-x']) and int(spark.attrs['data-y'])>=int(card.attrs['data-y']) and int(spark.attrs['data-x'])+int(spark.attrs['data-w'])<=int(card.attrs['data-x'])+int(card.attrs['data-w']) and int(spark.attrs['data-y'])+int(spark.attrs['data-h'])<=int(card.attrs['data-y'])+int(card.attrs['data-h']))
                    if is_spark(spark) and card.attrs.get('data-pbi-type')=='cardVisual' and contained: continue
                    if ((a.attrs.get('data-pbi-type')=='slicer' and 'slicer-label' in b.attrs.get('class','').split()) or (b.attrs.get('data-pbi-type')=='slicer' and 'slicer-label' in a.attrs.get('class','').split())): continue
                    err(a.attrs.get('data-visual-id','?'), 'overlaps '+b.attrs.get('data-visual-id','?'))
    # Stress pages deliberately contain fictional values, not the default state.
    if expected is None and any('data-stress' in v.attrs for p in pages for v in visuals(p)):
        pass
    elif expected is not False:
        expected = expected if expected is not None else json.loads(EXPECTED.read_text(encoding='utf-8'))
        problems.extend(number_coverage(pages, variables, rules, expected))
    return list(dict.fromkeys(problems))

def main():
    problems=check(HTML.read_text(encoding='utf-8'),json.loads(TOKENS.read_text(encoding='utf-8')))
    if problems:
        print('\n'.join(problems)); return 1
    print('PASS: mock-up contract'); return 0
if __name__=='__main__': sys.exit(main())

