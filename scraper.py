"""Collecte quotidienne. Les échecs restent séparés du dernier contenu valide."""
import json
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from email.utils import format_datetime

from sources import batch, fetch, outlines
from articles import html, rss, make_item
from bs4 import BeautifulSoup

OUTPUT = Path("veille.json")
IA = re.compile(r"\b(?:IA|intelligence artificielle|apprentissage automatique|machine learning|deep learning|artificial intelligence|réseaux de neurones|modèles de langage)\b",re.I)

def load(url):
    trace=[]
    r=fetch(url,trace)
    return r.content,r.url

def write_xml(e,items):
    channel=ET.SubElement(root:=ET.Element("rss",version="2.0"),"channel")
    for tag,value in [('title',e['title']),('link',e['htmlUrl']),('description',e['title'])]:
        ET.SubElement(channel,tag).text=value
    for article in items:
        item=ET.SubElement(channel,'item')
        for tag,key in [('title','titreArticle'),('link','lien'),('description','extrait')]:
            if article[key]:
                ET.SubElement(item,tag).text=article[key]
        date=article['publication']
        if date:
            # Date seule, sans prétendre connaître l'heure de publication.
            if len(date)==10:
                ET.SubElement(item,'{http://purl.org/dc/elements/1.1/}date').text=date
            else:
                ET.SubElement(item,'pubDate').text=format_datetime(datetime.fromisoformat(date))
    ET.indent(root)
    ET.ElementTree(root).write(e['xmlUrl'],encoding='utf-8',xml_declaration=True)

def extract(rule,site,reader):
    content,url=reader(rule.get("api",site))
    if "api" in rule:
        releases=json.loads(content)
        items=[]
        for release in releases:
            if release["draft"] or not release["published_at"]:
                continue
            date=datetime.fromisoformat(release["published_at"].replace("Z","+00:00"))
            item=make_item(release["name"] or release["tag_name"],release["html_url"],
                           release["body"] or "",date.isoformat())
            if item:
                items.append(item)
        return "API GitHub",len(releases),items
    fmt,total,items=html(content,url,rule)
    if rule.get("publication_meta"):
        for item in items[:5]:
            try:
                page,_=reader(item["lien"])
                stamp=BeautifulSoup(page,"html.parser").select_one('meta[property="article:published_time"]')
                if stamp:
                    item["publication"]=datetime.fromisoformat(stamp["content"].replace("Z","+00:00")).isoformat()
            except Exception as exc:
                print("Date indisponible",item["lien"],type(exc).__name__)
    return fmt,total,items

def collect(reader=load):
    config=json.loads(Path("configuration_scraping.json").read_text(encoding="utf8"))
    previous={s["id"]:s for s in json.loads(OUTPUT.read_text(encoding="utf8"))["sources"]} if OUTPUT.exists() else {}
    entries={e["xmlUrl"]:e for e in outlines()}
    def process(key):
        e=entries[key]
        source=dict(id=key,name=e['title'],axis=e['category'],items=[])
        try:
            if key in config:
                fmt,total,items=extract(config[key],e["htmlUrl"],reader)
            elif key.startswith("https://"):
                content,url=reader(key)
                fmt,total,items=rss(content,url)
            else:
                raise ValueError("Page sans rubrique d’actualités identifiée")
            now=datetime.now(timezone.utc)
            if e.get('topic')=='ia':
                items=[a for a in items if IA.search(a['titreArticle']+' '+a['extrait'])]
            items=[a for a in items if not a['publication'] or a['publication']<=now.isoformat()]
            if key in config:
                write_xml(e,items)
            source.update(items=items,format=fmt,count=total,collected=now.isoformat())
        except Exception as exc:
            last=previous.get(key,{})
            reason=str(exc) if isinstance(exc,ValueError) else type(exc).__name__
            source.update(error=reason[:140],items=last.get("items",[]),collected=last.get("collected"))
            print(e['title'],source["error"])
        return source
    results=batch(entries,process)
    snapshot=dict(checked=datetime.now(timezone.utc).isoformat(),sources=[results[key] for key in entries])
    tmp=OUTPUT.with_suffix(".tmp")
    tmp.write_text(json.dumps(snapshot,ensure_ascii=False),encoding="utf8")
    tmp.replace(OUTPUT)
    return snapshot

if __name__=="__main__":
    collect()
