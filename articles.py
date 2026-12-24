import re
from datetime import datetime, timezone
from urllib.parse import urljoin, urlsplit
import feedparser
from bs4 import BeautifulSoup

MONTHS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()
DIAGNOSTIC = re.compile(r"analyse en cours d.ajustement|actualité sans titre|synchronisation géométrique|rss\.app (?:trial|subscription)|feed not found",re.I)

def publication(raw, parsed=None):
    raw = raw.strip()
    for short,month in zip("janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.".split(), MONTHS):
        raw = raw.replace(" "+short+" ", " "+month+" ")
    try:
        # Keep calendar dates without adding an artificial publication time.
        match = re.search(r"(\d{1,2}) ([a-zéû]+) (\d{4})",raw.lower())
        if match and match[2] in MONTHS:
            return datetime(int(match[3]),MONTHS.index(match[2])+1,int(match[1])).date().isoformat()
        match = re.search(r"\d\d/\d\d/\d{4}",raw)
        if match:
            return datetime.strptime(match[0],"%d/%m/%Y").date().isoformat()
        if re.fullmatch(r"\d{4}-\d\d-\d\d",raw):
            return datetime.fromisoformat(raw).date().isoformat()
        if parsed:
            return datetime(*parsed[:6],tzinfo=timezone.utc).isoformat()
    except (ValueError, OverflowError):
        pass
    return ""

def make_item(title,link,summary,date):
    title = " ".join(title.split())
    summary = " ".join(summary.split())
    if not title or DIAGNOSTIC.search(title+" "+summary) or not valid(link):
        return None
    if summary.startswith("Consulter la ressource d'origine") or summary == title:
        summary = ""
    return dict(titreArticle=title,lien=link,extrait=summary[:277]+"…" if len(summary)>280 else summary,publication=date)

def valid(link):
    try:
        parts=urlsplit(link)
        return bool(parts.scheme in ('http','https') and parts.hostname and not parts.username)
    except ValueError:
        return False

def rss(content, url, legacy=False):
    data=feedparser.parse(content,response_headers={"content-location":url,"content-type":"application/xml"})
    if not data.version or (data.bozo and not data.entries):
        raise ValueError("Format RSS/Atom invalide")
    items={}
    for entry in data.entries:
        link=entry.get("link","").strip()
        if not link or link.startswith("#"):
            continue
        link=urljoin(url,link)
        desc=BeautifulSoup(entry.get("summary",""),"html.parser")
        date=publication(entry.get("published",""),entry.get("published_parsed"))
        if not date and not data.version.startswith("atom") and "dc" in data.namespaces:
            date=publication(entry.get("updated",""),entry.get("updated_parsed"))
        stamp=desc.select_one("time[datetime]")
        if stamp and "Publié le" in desc.get_text():
            date=publication(stamp['datetime'][:10]) or date
        item=make_item(entry.get("title",""),link,desc.get_text(" ",strip=True),"" if legacy else date)
        if item:
            items.setdefault(link,item)
    if data.entries and not items:
        raise ValueError("Aucun article valide (diagnostic ou lien absent)")
    return data.version,len(data.entries),list(items.values())

def html(content,url,rule):
    soup=BeautifulSoup(content,"html.parser")
    items={}
    for a in soup.select(rule["links"]):
        title=a.select_one(rule["title"]) if rule.get("title") else a
        if not title or len(title.get_text(strip=True))<15:
            continue
        link=urljoin(url,a["href"].strip())
        desc=a.select_one(rule["summary"]) if rule.get("summary") else None
        stamp=a.parent.select_one(rule["date"]) if rule.get("date") else None
        if a.parent.name == "h3":
            stamp=a.parent.parent.select_one("span.date")
        item=make_item(title.get_text(" ",strip=True),link,desc.get_text(strip=True) if desc else "",
                       publication(stamp.get_text(strip=True)) if stamp else "")
        if item:
            items.setdefault(link,item)
    if not items:
        raise ValueError("Page sans article reconnu")
    return "HTML",len(items),list(items.values())
