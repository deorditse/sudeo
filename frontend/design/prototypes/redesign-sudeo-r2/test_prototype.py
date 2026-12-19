import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).parent
class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.tags=[]; self.ids=set(); self.links=[]; self.feed(source)
    def handle_starttag(self, tag, attributes):
        attrs=dict(attributes); self.tags.append((tag,attrs))
        if 'id' in attrs: self.ids.add(attrs['id'])
        if tag=='a': self.links.append(attrs.get('href',''))

class PrototypeContracts(unittest.TestCase):
    def test_both_pages_have_single_main_and_h1(self):
        for filename in ['home.html','crm.html']:
            with self.subTest(page=filename):
                d=Document((ROOT/filename).read_text())
                self.assertEqual(sum(t=='main' for t,a in d.tags),1)
                self.assertEqual(sum(t=='h1' for t,a in d.tags),1)
    def test_home_blocks_and_no_founders(self):
        d=Document((ROOT/'home.html').read_text())
        self.assertTrue({'tasks','catalog','projects','process','faq','contact'} <= d.ids)
        self.assertNotIn('founders',d.ids)
    def test_crm_common_service_sections(self):
        d=Document((ROOT/'crm.html').read_text())
        self.assertTrue({'situations','approaches','deliverables','evidence','stages','estimate','faq','contact'} <= d.ids)
    def test_all_links_resolve_locally(self):
        for filename in ['home.html','crm.html']:
            for href in Document((ROOT/filename).read_text()).links:
                self.assertFalse(href.startswith(('http:','https:','javascript:')))
                target,_,fragment=href.partition('#'); path=ROOT/(target or filename)
                self.assertTrue(path.is_file(),href)
                if fragment:self.assertIn(fragment,Document(path.read_text()).ids,href)
    def test_no_submission_or_network_clients(self):
        for filename in ['home.html','crm.html']:
            source=(ROOT/filename).read_text();d=Document(source)
            self.assertFalse(any(t=='form' for t,a in d.tags))
            self.assertTrue(any(t=='button' and 'disabled' in a for t,a in d.tags))
            self.assertNotIn('fetch(',source);self.assertNotIn('XMLHttpRequest',source)
            self.assertIn('не отправляет',source)
            self.assertIn('prefers-reduced-motion',source)
if __name__=='__main__':unittest.main()
