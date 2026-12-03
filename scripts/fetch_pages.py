"""Fetch public pages for research. Reads URLS (space-separated) from the env and
writes pages/NN.raw (body as served) and pages/NN.txt (readable text) plus pages/index.tsv."""
import os, re, urllib.request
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
    open(f"pages/{i:02d}.txt", "w").write(text)
    rows.append(f"{i:02d}\t{status}\t{ctype}\t{url}")
    print(rows[-1])
open("pages/index.tsv", "w").write("\n".join(rows) + "\n")
