import json
import unittest
from pathlib import Path
from unittest.mock import patch
from tempfile import TemporaryDirectory
import scraper
from articles import rss, publication, valid, DIAGNOSTIC
from sources import outlines

class Tests(unittest.TestCase):
    def test_atom(self):
        atom=b"""<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>T</title>
        <link rel="self" href="/api"/><link rel="alternate" href="/news"/>
        <updated>2026-05-01T10:00:00Z</updated></entry></feed>"""
        item=rss(atom,"https://example.org/feed")[2][0]
        self.assertEqual(item["publication"],"")
        self.assertEqual(item["lien"],"https://example.org/news")
        dated=atom.replace(b"<updated>",b"<published>2025-02-02T03:04:05Z</published><updated>")
        self.assertTrue(rss(dated,"https://example.org/feed")[2][0]["publication"].startswith("2025-02-02"))
        self.assertEqual(publication("31 février 2026"),"")
        self.assertEqual(publication("23 déc. 2026"),"2026-12-23")

    def test_error(self):
        feed=b"<rss version='2.0'><channel><item><title>Test</title><link>https://example.org/article</link></item></channel></rss>"
        def fail(url):
            raise ValueError("HTTP 403")
        with TemporaryDirectory() as d, patch.object(scraper,"OUTPUT",Path(d)/"veille.json"), patch.object(scraper,"outlines",return_value=[outlines()[0]]):
            before=scraper.collect(lambda u:(feed,u))['sources'][0]
            after=scraper.collect(fail)['sources'][0]
            self.assertEqual(after['error'],'HTTP 403')
            self.assertEqual(before['items'],after['items'])
            self.assertEqual(before['collected'],after['collected'])
            self.assertEqual(before['items'][0]['publication'],'')
            with self.assertRaises(ValueError):
                rss(feed.replace(b'Test',b"Analyse en cours d'ajustement"),'https://example.org')
            self.assertEqual(rss(b"<rss version='2.0'><channel/></rss>",'https://example.org')[2],[])

    def test_catalogue(self):
        sources=json.loads(Path('veille.json').read_text(encoding="utf8"))["sources"]
        self.assertEqual([e['xmlUrl'] for e in outlines()],[s['id'] for s in sources])
        self.assertEqual(len(set(s['id'] for s in sources)),len(sources))
        self.assertEqual(set(s['axis'] for s in sources),set("carto institution materiel gnss geodesie drone archeo dd ia".split()))
        for s in sources:
            self.assertTrue(s["id"].startswith("https://") or Path(s["id"]).is_file())
            for a in s["items"]:
                self.assertTrue(valid(a["lien"]))
                self.assertFalse(DIAGNOSTIC.search(a["titreArticle"]))
                self.assertLessEqual(a['publication'],s['collected'])

if __name__=="__main__":
    unittest.main()
