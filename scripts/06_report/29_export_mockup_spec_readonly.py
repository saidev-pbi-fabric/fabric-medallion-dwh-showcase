"""Export visual contract metadata. Needs Python 3. Run: python scripts/06_report/29_export_mockup_spec_readonly.py. Expected: JSON spec and visual count per page."""
import importlib.util
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
module_spec=importlib.util.spec_from_file_location('contract_checker',ROOT/'scripts/06_report/23_check_mockup_contract_readonly.py')
checker=importlib.util.module_from_spec(module_spec); module_spec.loader.exec_module(checker)
OUTPUT=ROOT/'docs/report-build/contract/report_spec_v2.json'

def export():
    source=checker.HTML.read_text(encoding='utf-8')
    _,variables,rules,pages=checker.parse(source)
    result={'pages':[]}
    for page in pages:
        record={'id':page.attrs.get('id',''), 'width':int(page.attrs['data-page-width']), 'height':int(page.attrs['data-page-height']), 'visuals':[]}
        for visual in checker.visuals(page):
            a=visual.attrs
            item={'id':a.get('data-visual-id'), 'type':a.get('data-pbi-type')}
            for key in ('x','y','w','h','z'):
                try: item[key]=int(a.get('data-'+key,''))
                except ValueError: item[key]=None
            for out,key in [('fields','fields'),('filters','filter'),('interactions','interaction'),('tooltips','tooltip'),('formats','format'),('alt','alt'),('tab','tab'),('states','states'),('sort','sort'),('null','null')]: item[out]=a.get('data-'+key)
            colours=set(); fonts=set()
            for node in [visual,*visual.descendants()]:
                style=checker.computed(node,variables,rules)
                for key in ('color','background','background-color','fill','stroke','border-color'):
                    c=checker.colour(style.get(key,''))
                    if c: colours.add(c)
                family=style.get('font-family','').strip("'\"")
                size=style.get('font-size','')
                if family and size.endswith('pt'): fonts.add((family,size))
            item['colours']=sorted(colours)
            item['fonts']=[{'family':family,'size_pt':float(size[:-2])} for family,size in sorted(fonts)]
            record['visuals'].append(item)
        result['pages'].append(record)
        print(f"{record['id']}: {len(record['visuals'])} visuals exported")
    OUTPUT.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
if __name__=='__main__': export()
