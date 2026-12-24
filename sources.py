import json
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from functools import lru_cache

import requests
from bs4 import BeautifulSoup
from protego import Protego

BOT = "VeilleTopo"
def request(url):
    return requests.get(url, headers={"User-Agent": BOT + "/1.0"}, timeout=12, allow_redirects=False)

@lru_cache(None)
def rules(origin):
    url = origin + "/robots.txt"
    for _ in range(5):
        r = request(url)
        if r.status_code in (404,410):
            return Protego.parse("")
        if not r.is_redirect:
            if r.status_code != 200 or "<html" in r.text.lower():
                raise ValueError(f"robots.txt HTTP {r.status_code} non exploitable")
            return Protego.parse(r.content.decode("utf8","replace"))
        url = urljoin(url,r.headers["Location"])
    raise ValueError("robots.txt redirections")

def fetch(url, trace):
    for _ in range(7):
        parts = urlsplit(url)
        if parts.scheme not in ("https","http") or not parts.hostname:
            raise ValueError("URL invalide")
        policy = rules(parts.scheme + "://" + parts.netloc)
        if not policy.can_fetch(url,BOT):
            raise ValueError("robots.txt interdit")
        if (policy.crawl_delay(BOT) or 0) > 1200:
            raise ValueError("Délai robots supérieur à 20 minutes")
        time.sleep(policy.crawl_delay(BOT) or 0.3)
        r = request(url)
        trace.append(f"{r.status_code} {r.url}")
        if not r.is_redirect:
            if r.status_code != 200:
                raise ValueError(f"HTTP {r.status_code}")
            return r
        url = urljoin(url,r.headers["Location"])
    raise ValueError("redirections")

def outlines():
    return [e.attrib for e in ET.parse("feeds.opml").iter("outline") if e.get("xmlUrl")]

def batch(urls, fn):
    groups = {}
    for url in dict.fromkeys(urls):
        groups.setdefault(urlsplit(url).netloc,[]).append(url)
    with ThreadPoolExecutor(10) as pool:
        return dict(pair for group in pool.map(lambda g: [(u,fn(u)) for u in g], groups.values()) for pair in group)
