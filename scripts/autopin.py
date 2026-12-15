#!/usr/bin/env python3
"""Create Pinterest pins for new Kindred Space Finds posts.

Reads published posts from the WordPress REST API, finds the vertical
Pinterest image each post carries (<figure class="ksf-pinsave"><img ...>),
and creates one pin per post through the Pinterest API v5. Posts already
pinned are recorded in state/posted.json so they are never pinned twice.

Environment variables
  PINTEREST_APP_ID, PINTEREST_APP_SECRET, PINTEREST_REFRESH_TOKEN
      Used to get a fresh access token on every run (recommended).
  PINTEREST_ACCESS_TOKEN
      Alternative to the three above (expires after about 30 days).
  Boards, the live switch and pins per run come from autopin-config.json.
  SITE_URL                Default https://kindredspacefinds.com
  MAX_PINS_PER_RUN        Overrides pins_per_run from the config.
  ONLY_AFTER              Optional ISO date: ignore posts published before it.
  PINTEREST_API_BASE      Set to https://api-sandbox.pinterest.com/v5 to test
                          with a Trial-access app (sandbox token).
  DRY_RUN                 "1" dry run, "0" live, "auto" (default) follows config "live".
  CHECK                   "1": read-only check of token, account and boards.
"""
import base64
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

API = "https://api.pinterest.com/v5"
# Trial-access apps can only create pins in the sandbox (visible only to you).
PIN_API = os.environ.get("PINTEREST_API_BASE") or API
UA = "ksf-autopin/1.0 (+https://kindredspacefinds.com)"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE_FILE = os.path.join(ROOT, "state", "posted.json")


def http(method, url, data=None, headers=None, form=False):
    headers = dict(headers or {})
    headers.setdefault("User-Agent", UA)
    body = None
    if data is not None:
        if form:
            body = urllib.parse.urlencode(data).encode()
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        else:
            body = json.dumps(data).encode()
            headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            raw = r.read().decode()
            return r.status, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as e:
        raw = e.read().decode(errors="replace")
        try:
            return e.code, json.loads(raw)
        except ValueError:
            return e.code, {"raw": raw[:500]}


class PinFigureParser(HTMLParser):
    """Finds the first <img> inside <figure class="... ksf-pinsave ...">."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.img = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "figure" and "ksf-pinsave" in (a.get("class") or "").split():
            self.depth += 1
        elif tag == "figure" and self.depth:
            self.depth += 1
        elif tag == "img" and self.depth and self.img is None:
            self.img = a

    def handle_endtag(self, tag):
        if tag == "figure" and self.depth:
            self.depth -= 1


def extract_pin(content_html):
    p = PinFigureParser()
    p.feed(content_html or "")
    if not p.img or not p.img.get("src"):
        return None
    return {
        "image": p.img["src"],
        "alt": p.img.get("alt", ""),
        "description": p.img.get("data-pin-description", ""),
    }


def clean(text, limit):
    text = re.sub(r"<[^>]+>", "", html.unescape(text or ""))
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0]
    return cut.rstrip(",;:") + "…"


def access_token():
    app_id = os.environ.get("PINTEREST_APP_ID")
    secret = os.environ.get("PINTEREST_APP_SECRET")
    refresh = os.environ.get("PINTEREST_REFRESH_TOKEN")
    if app_id and secret and refresh:
        basic = base64.b64encode(f"{app_id}:{secret}".encode()).decode()
        status, data = http(
            "POST",
            f"{API}/oauth/token",
            {"grant_type": "refresh_token", "refresh_token": refresh},
            {"Authorization": f"Basic {basic}"},
            form=True,
        )
        if status == 200 and data.get("access_token"):
            return data["access_token"]
        sys.exit(f"Could not refresh the Pinterest token ({status}): {data}")
    token = os.environ.get("PINTEREST_ACCESS_TOKEN")
    if token:
        return token
    sys.exit("Set PINTEREST_APP_ID/APP_SECRET/REFRESH_TOKEN or PINTEREST_ACCESS_TOKEN.")


def load_state():
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {"posted": {}}


def save_state(state):
    os.makedirs(os.path.dirname(STATE_FILE), exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2, sort_keys=True)
        f.write("\n")


def fetch_posts(site):
    posts, page = [], 1
    while page <= 5:  # newest 250 posts is plenty
        url = (f"{site}/wp-json/wp/v2/posts?status=publish&per_page=50&page={page}"
               "&orderby=date&order=desc&_fields=id,date_gmt,link,title,excerpt,content,categories")
        status, data = http("GET", url)
        if status == 400 or not data:
            break
        if status != 200 or not isinstance(data, list):
            sys.exit(f"WordPress API error {status}: {str(data)[:300]}")
        posts.extend(data)
        if len(data) < 50:
            break
        page += 1
    return posts


def norm(url):
    return (url or "").split("?")[0].split("#")[0].rstrip("/").replace("http://", "https://").lower()


def board_links(board, token):
    """Links of every pin already on a board (up to 1,000 pins)."""
    links, bookmark = set(), None
    for _ in range(10):
        url = f"{PIN_API}/boards/{board}/pins?page_size=100" + (f"&bookmark={bookmark}" if bookmark else "")
        status, data = http("GET", url, headers={"Authorization": f"Bearer {token}"})
        if status != 200:
            print(f"Could not list pins on board {board} ({status}); duplicate check skipped.",
                  file=sys.stderr)
            break
        links.update(norm(p.get("link")) for p in data.get("items", []) if p.get("link"))
        bookmark = data.get("bookmark")
        if not bookmark:
            break
    return links


CONFIG_FILE = os.path.join(ROOT, "autopin-config.json")
PET_FALLBACK = "Home Organization Ideas"


def load_config():
    try:
        with open(CONFIG_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {"live": False, "boards": {}}


def board_name_for(post, config):
    """Board name from autopin-config.json, by category (and title words where set)."""
    cats = [int(c) for c in post.get("categories", [])]
    title = clean(post["title"]["rendered"], 300).lower()
    words = set(re.findall(r"[a-z]+", title))
    fallback = None
    for name, rule in config.get("boards", {}).items():
        if not any(c in rule.get("categories", []) for c in cats):
            continue
        need = rule.get("title_words")
        if need and not words.intersection(need):
            continue
        if need:
            return name  # a title-matched board (pets) wins
        fallback = fallback or name
    return fallback


def list_boards(token):
    boards, bookmark = {}, None
    for _ in range(10):
        url = f"{PIN_API}/boards?page_size=100" + (f"&bookmark={bookmark}" if bookmark else "")
        status, data = http("GET", url, headers={"Authorization": f"Bearer {token}"})
        if status != 200:
            sys.exit(f"Could not list boards ({status}): {data}")
        for b in data.get("items", []):
            boards[b["name"].strip().lower()] = b
        bookmark = data.get("bookmark")
        if not bookmark:
            break
    return boards


def account_links(token):
    """Links of every pin on the account (all boards), so nothing is pinned twice,
    whoever made the first pin (RSS auto-publish, another tool, by hand)."""
    links, bookmark = set(), None
    for _ in range(30):
        url = f"{PIN_API}/pins?page_size=100" + (f"&bookmark={bookmark}" if bookmark else "")
        status, data = http("GET", url, headers={"Authorization": f"Bearer {token}"})
        if status != 200:
            sys.exit(f"Could not list the account's pins ({status}); stopping so nothing is pinned twice.")
        links.update(norm(p.get("link")) for p in data.get("items", []) if p.get("link"))
        bookmark = data.get("bookmark")
        if not bookmark:
            break
    return links


def check():
    """Read-only check of the Pinterest connection: token, account, boards."""
    for k in ("PINTEREST_APP_ID", "PINTEREST_APP_SECRET", "PINTEREST_REFRESH_TOKEN", "PINTEREST_ACCESS_TOKEN"):
        print(f"{k}: {'set' if os.environ.get(k) else 'MISSING'}")
    print(f"API base: {PIN_API}")
    token = access_token()
    status, acct = http("GET", f"{API}/user_account", headers={"Authorization": f"Bearer {token}"})
    print(f"user_account ({status}): username={acct.get('username')} type={acct.get('account_type')}")
    boards = list_boards(token)
    print(f"{len(boards)} board(s):")
    for b in boards.values():
        print(f"  {b['id']}  {b['name']}  pins={b.get('pin_count')} privacy={b.get('privacy')}")
    config = load_config()
    for name in config.get("boards", {}):
        print(f"config board '{name}': {'exists' if name.lower() in boards else 'will be created'}")
    print(f"{len(account_links(token))} distinct link(s) already pinned on the account.")


def pick(candidates, done_count, n, food_cats):
    """Two of every three pins from food/kitchen posts, one from the rest; newest first."""
    food = [c for c in candidates if any(int(x) in food_cats for x in c[0].get("categories", []))]
    other = [c for c in candidates if c not in food]
    food.sort(key=lambda c: c[0].get("date_gmt", ""), reverse=True)
    other.sort(key=lambda c: c[0].get("date_gmt", ""), reverse=True)
    out = []
    for i in range(n):
        want_food = (done_count + i) % 3 != 2
        first, second = (food, other) if want_food else (other, food)
        src = first if first else second
        if not src:
            break
        out.append(src.pop(0))
    return out


def main():
    if os.environ.get("CHECK") == "1":
        return check()
    config = load_config()
    site = os.environ.get("SITE_URL", "https://kindredspacefinds.com").rstrip("/")
    mode = os.environ.get("DRY_RUN", "auto")
    dry = (not config.get("live")) if mode in ("", "auto") else mode == "1"
    max_pins = int(os.environ.get("MAX_PINS_PER_RUN") or config.get("pins_per_run", 1))
    preview = int(os.environ.get("PREVIEW", "12"))
    only_after = os.environ.get("ONLY_AFTER", "")
    skip_words = [w.lower() for w in config.get("skip_title_words", [])]
    food_cats = set(config.get("food_categories", [18, 19, 20, 7]))
    print(f"Mode: {'DRY RUN (nothing is posted)' if dry else 'LIVE'}")

    state = load_state()
    done = state.setdefault("posted", {})
    candidates = []
    for post in fetch_posts(site):
        if str(post["id"]) in done:
            continue
        if only_after and post.get("date_gmt", "") < only_after:
            continue
        title = clean(post["title"]["rendered"], 300).lower()
        if any(w in title for w in skip_words):
            continue
        pin = extract_pin(post.get("content", {}).get("rendered", ""))
        if not pin:
            continue
        board = board_name_for(post, config) or PET_FALLBACK
        candidates.append((post, pin, board))

    print(f"{len(candidates)} post(s) waiting for a pin.")
    if dry:
        plan = pick(list(candidates), len(done), preview, food_cats)
        print(f"Next {len(plan)} pins, in order ({max_pins} per run):")
        for i, (post, pin, board) in enumerate(plan, 1):
            print(f"  {i:2}. [{board}] {clean(post['title']['rendered'], 90)}")
        if plan:
            post, pin, board = plan[0]
            print("First pin in full:", json.dumps({
                "board": board, "title": clean(post["title"]["rendered"], 100),
                "description": clean(pin["description"] or post["excerpt"]["rendered"], 800),
                "link": post["link"], "image": pin["image"]}, ensure_ascii=False, indent=2))
        return

    token = access_token()
    boards = list_boards(token)
    existing = account_links(token)
    fresh = []
    for post, pin, board in candidates:
        if norm(post["link"]) in existing:
            done[str(post["id"])] = {"pin_id": None, "link": post["link"],
                                     "note": "already pinned on the account, skipped"}
        else:
            fresh.append((post, pin, board))
    save_state(state)

    for post, pin, board_name in pick(fresh, len(done), max_pins, food_cats):
        board = boards.get(board_name.lower())
        if not board:
            rule = config.get("boards", {}).get(board_name, {})
            status, data = http("POST", f"{PIN_API}/boards",
                                {"name": board_name, "description": rule.get("description", ""),
                                 "privacy": "PUBLIC"},
                                {"Authorization": f"Bearer {token}"})
            if status not in (200, 201) or not data.get("id"):
                sys.exit(f"Could not create board '{board_name}' ({status}): {data}")
            print(f"Created board '{board_name}' -> {data['id']}")
            boards[board_name.lower()] = board = data
        title = clean(post["title"]["rendered"], 100)
        body = {
            "board_id": board["id"],
            "title": title,
            "description": clean(pin["description"] or post["excerpt"]["rendered"], 800),
            "link": post["link"],
            "alt_text": clean(pin["alt"], 500),
            "media_source": {"source_type": "image_url", "url": pin["image"]},
        }
        status, data = http("POST", f"{PIN_API}/pins", body, {"Authorization": f"Bearer {token}"})
        if status in (200, 201) and data.get("id"):
            done[str(post["id"])] = {
                "pin_id": data["id"],
                "board_id": board["id"],
                "board": board_name,
                "link": post["link"],
                "pinned_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            }
            save_state(state)
            print(f"Pinned post {post['id']} -> pin {data['id']} on '{board_name}': {title}")
            time.sleep(5)
        else:
            print(f"Failed to pin post {post['id']} ({status}): {data}", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
