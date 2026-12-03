"""Fetch public pages for research. Reads URLS (space-separated) from the env and
writes pages/NN.raw (body as served) and pages/NN.txt (readable text) plus pages/index.tsv."""
import json, os, re, urllib.request
from bs4 import BeautifulSoup

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
os.makedirs("pages", exist_ok=True)
rows = []
for i, url in enumerate(os.environ["URLS"].split()):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en-US,en"})
        with urllib.request.urlopen(req, timeout=30) as r:
            status, ctype, body = r.status, r.headers.get("Content-Type", ""), r.read()
    except Exception as e:  # keep going on errors
        status, ctype, body = getattr(e, "code", "ERR"), "", str(e).encode()
    open(f"pages/{i:02d}.raw", "wb").write(body)
    text = body.decode("utf-8", "replace")
    if "html" in ctype:
        soup = BeautifulSoup(text, "html.parser")
        metas = [f"{m.get('property') or m.get('name')}: {m.get('content')}"
                 for m in soup.find_all("meta") if m.get("content") and (m.get("property") or m.get("name"))]
        title = soup.title.get_text(strip=True) if soup.title else ""
        for t in soup(["script", "style", "noscript", "svg"]):
            t.decompose()
        text = "TITLE: " + title + "\n" + "\n".join(metas) + "\n\n" + re.sub(r"\n\s*\n+", "\n\n", soup.get_text("\n"))
    if "unsplash.com/napi/" in url:
        try:
            d = json.loads(body)
            items = d.get("results", [d])
            text = "\n".join(
                f"id={(p.get('urls') or {}).get('raw','').split('/')[-1].split('?')[0]} slug={p.get('slug')} "
                f"premium={p.get('premium')} plus={p.get('plus')} {p.get('width')}x{p.get('height')} "
                f"user={(p.get('user') or {}).get('name')} @{(p.get('user') or {}).get('username')} "
                f"desc={p.get('description')} | alt={p.get('alt_description')}" for p in items)
        except Exception as e:
            text = "parse error " + str(e) + "\n" + text[:3000]
    open(f"pages/{i:02d}.txt", "w").write(text)
    print(f"=====PAGE {i:02d} {status} {url}\n{text[:60000]}\n=====END {i:02d}")
    rows.append(f"{i:02d}\t{status}\t{ctype}\t{url}")
    print(rows[-1])
open("pages/index.tsv", "w").write("\n".join(rows) + "\n")
