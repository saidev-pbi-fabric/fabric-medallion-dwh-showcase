"""Test the mock-up contract checker. Needs Python 3. Run: python scripts/06_report/23_test_check_mockup_contract_readonly.py. Expected: PASS line when all checks succeed."""
import importlib.util
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]
spec=importlib.util.spec_from_file_location('checker',ROOT/'scripts/06_report/23_check_mockup_contract_readonly.py')
c=importlib.util.module_from_spec(spec); spec.loader.exec_module(c)
TOKENS=json.loads(c.TOKENS.read_text(encoding='utf-8'))
ATTR='data-visual-id="one" data-pbi-type="textbox" data-x="16" data-y="16" data-w="200" data-h="40" data-z="1" data-fields="none" data-filter="none" data-interaction="none" data-tooltip="none" data-format="none" data-alt="label" data-tab="1" data-states="none" data-sort="none" data-null="none" style="left:16px;top:16px;width:200px;height:40px;z-index:1"'
def page(content,css=''):
    return f'<style>body{{font-family:\'Segoe UI\';font-size:9pt;color:#17171c;background:#ffffff}} {css}</style><body><main id="p" data-page-width="1120" data-page-height="630">{content}</main></body>'
def visual(attrs=ATTR, text='Text'): return f'<div class="visual" {attrs}>{text}</div>'
class ContractTests(unittest.TestCase):
    def test_real_html_passes(self): self.assertEqual([],c.check(c.HTML.read_text(encoding='utf-8'),TOKENS))
    def test_visible_number_coverage_pass(self):
        expected={'states':{'default':{'visible_labels':{'one':['12.3%', '2012']}}}}
        html=page(visual(text='12.3% in 2012'))
        self.assertEqual([], c.check(html,TOKENS,expected))
    def test_visible_number_coverage_reports_both_directions(self):
        expected={'states':{'default':{'visible_labels':{'one':['12.3%', '2012']}}}}
        html=page(visual(text='12.4% in 2012'))
        errors=c.check(html,TOKENS,expected)
        self.assertTrue(any('visible number 12.4% unmatched' in e for e in errors))
        self.assertTrue(any('expected visible number 12.3% missing' in e for e in errors))
    def test_visible_number_uses_rounded_source(self):
        expected=json.loads(c.EXPECTED.read_text(encoding='utf-8'))
        expected['states']['default']['visuals']['summary-sales']['value']=15000000
        errors=c.check(c.HTML.read_text(encoding='utf-8'),TOKENS,expected)
        self.assertTrue(any('visible number $16.34M unmatched' in e for e in errors))
        self.assertTrue(any('expected visible number $15.00M missing' in e for e in errors))
    def test_failures(self):
        base=visual()
        cases={
          'missing attribute': (visual(ATTR.replace('data-fields="none" ','')),'missing data-fields'),
          'missing alt': (visual(ATTR.replace('data-alt="label" ','')),'missing data-alt'),
          'missing tab': (visual(ATTR.replace('data-tab="1" ','')),'missing data-tab'),
          'canvas': (visual(ATTR.replace('data-x="16"','data-x="1000"').replace('left:16px','left:1000px')),'outside canvas'),
          'overlap': (base+visual(ATTR.replace('one','two')),'overlaps'),
          'grid': (visual(ATTR.replace('data-x="16"','data-x="17"').replace('left:16px','left:17px')),'off 4 px grid'),
          'textbox': (visual(ATTR.replace('data-h="40"','data-h="20"').replace('height:40px','height:20px')),'below minimum'),
          'button': (visual(ATTR.replace('textbox','actionButton').replace('data-h="40"','data-h="28"').replace('height:40px','height:28px')),'below minimum'),
          'slicer': (visual(ATTR.replace('textbox','slicer').replace('data-h="40"','data-h="32"').replace('height:40px','height:32px')),'below minimum'),
          'card': (visual(ATTR.replace('textbox','cardVisual')),'below minimum'),
          'chart': (visual(ATTR.replace('textbox','lineChart')),'below minimum'),
          'spark': (visual(ATTR.replace('textbox','areaChart').replace('one','spark').replace('data-w="200"','data-w="96"').replace('width:200px','width:96px')),'below minimum'),
          'units': (visual(ATTR, '<span style="font-size:12px">x</span>'),'not in pt'),
          'font': (visual(ATTR, '<span style="font-family:Arial">x</span>'),'font Arial'),
          'small font': (visual(ATTR, '<span style="font-size:7pt">x</span>'),'below 8 pt'),
          'sizes': (visual(ATTR, ''.join(f'<span style="font-size:{n}pt">x</span>' for n in (8,9,10,11,14,21))),'more than 5 font sizes'),
          'colour': (visual(ATTR,'<span style="color:#abcdef">x</span>'),'not in tokens'),
          'contrast': (visual(ATTR,'<span style="color:#d9d9dd">x</span>'),'text contrast'),
          'visual count': (base*17,'more than 16 visuals'),
          'card count': (visual(ATTR.replace('textbox','cardVisual'))*6,'more than 5 cards'),
          'mismatched geometry': (visual(ATTR.replace('left:16px','left:20px')),'does not match data geometry'),
        }
        for name,(html,expected) in cases.items():
            with self.subTest(rule=name): self.assertTrue(any(expected in e for e in c.check(page(html),TOKENS,False)),name)
    def test_d2_rules(self):
        source=c.HTML.read_text(encoding='utf-8')
        cases={
          'column grid': (source.replace('data-x="292"', 'data-x="296"', 1).replace('left:292px', 'left:296px', 1), 'off column grid'),
          'margin': (source.replace('data-x="16"', 'data-x="12"', 1).replace('left:16px', 'left:12px', 1), 'margin below'),
          'gap': (source.replace('data-x="636"', 'data-x="632"', 1).replace('left:636px', 'left:632px', 1).replace('data-y="24"', 'data-y="16"', 1).replace('top:24px', 'top:16px', 1), 'horizontal gap below'),
          'tab order': (source.replace('data-tab="2"', 'data-tab="1"', 1), 'tab order'),
          'type': (source.replace('data-pbi-type="cardVisual"', 'data-pbi-type="badType"', 1), 'unknown visual type'),
          'weight': (source.replace('font-weight:700', 'font-weight:500', 1), 'font weight'),
          'svg scaling': (source.replace('viewBox="0 0 510 318"', 'viewBox="0 0 510 318" preserveAspectRatio="none"', 1), 'SVG text scaled'),
          'svg box': (source.replace('viewBox="0 0 510 318"', 'viewBox="0 0 511 318"', 1), 'SVG viewBox'),
          'card padding': (source.replace('padding-left:12px', 'padding-left:16px', 1), 'card left padding differs'),
        }
        for name,(changed,message) in cases.items():
            with self.subTest(rule=name):
                self.assertFalse(any(message in e for e in c.check(source,TOKENS)))
                self.assertTrue(any(message in e for e in c.check(changed,TOKENS)),name)
    def test_allowed_spark_on_card(self):
        card=visual(ATTR.replace('textbox','cardVisual').replace('data-h="40"','data-h="116"').replace('height:40px','height:116px'))
        spark=visual(ATTR.replace('one','spark').replace('textbox','areaChart').replace('data-w="200"','data-w="100"').replace('width:200px','width:100px'))
        self.assertFalse(any('overlaps' in e for e in c.check(page(card+spark),TOKENS,False)))
if __name__=='__main__':
    result=unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromTestCase(ContractTests))
    if result.wasSuccessful(): print('PASS: mock-up contract tests')
    raise SystemExit(not result.wasSuccessful())
