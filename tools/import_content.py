#!/usr/bin/env python3
"""Import posts from the old sites into this repo, then copy their images locally.

Sources
  WordPress  (erinrobinson.info)                public REST API, /wp-json/wp/v2/
  Squarespace (openscienceleadershipcoaching.com)  public JSON view, /blog?format=json

Usage
  python3 tools/import_content.py all        # wordpress + squarespace + images
  python3 tools/import_content.py wordpress
  python3 tools/import_content.py squarespace
  python3 tools/import_content.py images     # download remote images referenced anywhere in src/

Run this BEFORE pointing the domains at GitHub Pages: once DNS moves, the old
servers are no longer reachable at these addresses.

Re-running is safe: files are overwritten, so local edits to imported posts
would be lost. After you start editing posts, only run `images`.
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString
from markdownify import markdownify

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

WP_BASE = "https://erinrobinson.info"
WP_PAGES = {"dissesrtation": "/dissertation/"}  # WordPress page slug -> new URL
SQ_BASE = "https://openscienceleadershipcoaching.com"
SQ_COLLECTION = "/blog"

UA = "Mozilla/5.0 (site migration script; +https://erinrobinson.info)"


# ---------------------------------------------------------------- fetching

def fetch(url: str) -> tuple[bytes, dict]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read(), dict(r.headers)
        except Exception as e:  # noqa: BLE001
            if attempt == 3:
                raise RuntimeError(f"GET {url} failed: {e}") from e
            time.sleep(2 * (attempt + 1))
    raise AssertionError


def fetch_json(url: str):
    body, headers = fetch(url)
    return json.loads(body.decode("utf-8")), headers


# ---------------------------------------------------------------- helpers

def yaml_str(s: str) -> str:
    return json.dumps(s, ensure_ascii=False)  # JSON strings are valid YAML


def front_matter(data: dict) -> str:
    lines = ["---"]
    for k, v in data.items():
        if v is None or v == [] or v == "":
            continue
        if isinstance(v, list):
            lines.append(f"{k}: [{', '.join(yaml_str(str(x)) for x in v)}]")
        else:
            lines.append(f"{k}: {yaml_str(str(v))}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def plain_summary(html_text: str, limit: int = 220) -> str:
    text = BeautifulSoup(html_text, "html.parser").get_text(" ", strip=True)
    text = re.sub(r"\s+", " ", html.unescape(text)).strip()
    text = re.sub(r"\s+([.,;:!?)\]])", r"\1", text)
    text = re.sub(r"([(\[])\s+", r"\1", text)
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0]
    return cut.rstrip(",;:.") + "…"


def embed_html(src: str) -> str:
    src = src.strip()
    p = urllib.parse.urlparse(src)
    host = p.netloc.lower()
    vid = None
    if "youtube.com" in host:
        q = urllib.parse.parse_qs(p.query)
        vid = (q.get("v") or [None])[0]
        if not vid and p.path.startswith("/embed/"):
            vid = p.path.split("/")[2]
    elif "youtu.be" in host:
        vid = p.path.strip("/")
    if vid:
        return (f'<div class="embed"><iframe src="https://www.youtube-nocookie.com/embed/{vid}" '
                f'title="YouTube video" loading="lazy" allowfullscreen></iframe></div>')
    if "vimeo.com" in host and "player." not in host:
        vid = p.path.strip("/").split("/")[0]
        return (f'<div class="embed"><iframe src="https://player.vimeo.com/video/{vid}" '
                f'title="Vimeo video" loading="lazy" allowfullscreen></iframe></div>')
    if host:
        return f'<div class="embed"><video controls preload="metadata" src="{html.escape(src)}"></video></div>'
    return ""


# ---------------------------------------------------------------- HTML -> Markdown

RAW_CLASSES = {"gallery", "callout", "embed"}


def is_raw_block(t) -> bool:
    """Elements kept as HTML inside the Markdown (Markdown can't express them)."""
    if t.name in ("figure", "iframe", "video", "table"):
        return True
    return t.name == "div" and bool(set(t.get("class", [])) & RAW_CLASSES)


def clean_html(fragment: str) -> BeautifulSoup:
    soup = BeautifulSoup(fragment, "html.parser")

    for t in soup.find_all(["script", "style", "noscript"]):
        t.decompose()

    # Squarespace video/embed blocks keep their player in data-html
    for el in soup.select("[data-html]"):
        inner = BeautifulSoup(html.unescape(el["data-html"]), "html.parser")
        iframe = inner.find("iframe")
        if iframe and iframe.get("src"):
            el.replace_with(BeautifulSoup(embed_html(iframe["src"]) or str(iframe), "html.parser"))

    for img in soup.find_all("img"):
        src = img.get("data-image") or img.get("data-src") or img.get("src") or ""
        alt = img.get("alt", "")
        for a in list(img.attrs):
            del img[a]
        img["src"] = src
        img["alt"] = alt
        img["loading"] = "lazy"
        if not src:
            img.decompose()

    # Squarespace image block: reduce to <figure><img><figcaption>
    for fig in soup.find_all("figure"):
        img = fig.find("img")
        if not img:
            continue
        cap = fig.find(class_=re.compile("caption")) or fig.find("figcaption")
        link = img.find_parent("a")
        new = soup.new_tag("figure")
        target = new
        if link and link.get("href"):
            a = soup.new_tag("a", href=link["href"])
            new.append(a)
            target = a
        target.append(img.extract())
        if cap and cap.get_text(strip=True):
            fc = soup.new_tag("figcaption")
            fc.string = cap.get_text(" ", strip=True)
            new.append(fc)
        fig.replace_with(new)

    for iframe in soup.find_all("iframe"):
        keep = {k: iframe.get(k) for k in ("src", "title", "allowfullscreen") if iframe.get(k) is not None}
        iframe.attrs = keep
        iframe["loading"] = "lazy"
        if iframe.find_parent("div", class_="embed") is None:
            wrapper = soup.new_tag("div", attrs={"class": "embed tall" if "docs.google.com/document" in keep.get("src", "") or "figma" in keep.get("src", "") else "embed"})
            iframe.wrap(wrapper)

    for el in soup.find_all(True):
        for a in ("style", "class", "id", "data-block-type", "data-block-json"):
            if a in el.attrs and not (a == "class" and set(el.get("class", [])) & {"embed", "gallery", "callout", "tall", "button"}):
                del el[a]
        for a in [k for k in el.attrs if k.startswith("data-")]:
            del el[a]

    for span in soup.find_all("span"):
        span.unwrap()

    # Drop empty paragraphs / divs
    for el in soup.find_all(["p", "div", "h1", "h2", "h3", "h4"]):
        if el.find(["img", "iframe", "video", "figure"]):
            continue
        if not el.get_text(strip=True).replace("\xa0", ""):
            el.decompose()
    return soup


def to_markdown(fragment: str) -> str:
    soup = clean_html(fragment)
    raws: list[str] = []

    def stash(el):
        token = f"RAWHTMLBLOCK{len(raws):04d}"
        raws.append(str(el))
        holder = soup.new_tag("p")
        holder.string = token
        el.replace_with(holder)

    # outermost raw blocks only; anything nested inside one travels with it
    top = [t for t in soup.find_all(is_raw_block) if t.find_parent(is_raw_block) is None]
    for el in top:
        stash(el)

    md = markdownify(str(soup), heading_style="ATX", bullets="-", escape_underscores=False)
    md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
    for i, raw in enumerate(raws):
        md = md.replace(f"RAWHTMLBLOCK{i:04d}", "\n" + raw + "\n")
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


# ---------------------------------------------------------------- WordPress (Divi)

SHORTCODE = re.compile(r"\[(/?)(et_pb_\w+)([^\]]*)\]")
ATTR = re.compile(r"(\w+)=[\"“”″]([^\"“”″]*)[\"“”″]")


def divi_attrs(raw_attrs: str) -> dict:
    return {k: v.strip() for k, v in ATTR.findall(html.unescape(raw_attrs))}


class WordPress:
    def __init__(self, base: str, getter=fetch_json):
        self.base = base.rstrip("/")
        self.get = getter
        self._media: dict[int, dict] = {}

    def api(self, path: str, **params):
        qs = urllib.parse.urlencode(params)
        return self.get(f"{self.base}/wp-json/wp/v2/{path}?{qs}")

    def all(self, path: str, **params):
        out, page = [], 1
        while True:
            data, headers = self.api(path, per_page=100, page=page, **params)
            out.extend(data)
            total = int({k.lower(): v for k, v in headers.items()}.get("x-wp-totalpages", 1))
            if page >= total:
                return out
            page += 1

    def media(self, mid: int) -> dict:
        if not mid:
            return {}
        if mid not in self._media:
            try:
                data, _ = self.api(f"media/{mid}", _fields="source_url,alt_text,caption")
                self._media[mid] = data
            except RuntimeError as e:
                print(f"  ! media {mid}: {e}", file=sys.stderr)
                self._media[mid] = {}
        return self._media[mid]

    def divi_to_html(self, raw: str) -> str:
        cta_stack: list[str] = []

        def repl(m: re.Match) -> str:
            closing, name, attrs_raw = m.group(1), m.group(2), m.group(3)
            a = divi_attrs(attrs_raw)
            if name == "et_pb_cta":
                if closing:
                    btn = cta_stack.pop() if cta_stack else ""
                    return f"{btn}</div>"
                btn = ""
                if a.get("button_url"):
                    btn = f'<p><a class="button" href="{html.escape(a["button_url"])}">{html.escape(a.get("button_text") or "Learn more")}</a></p>'
                cta_stack.append(btn)
                title = f'<p><strong>{html.escape(a["title"])}</strong></p>' if a.get("title") else ""
                return f'<div class="callout">{title}'
            if closing:
                return ""
            if name == "et_pb_image" and a.get("src"):
                img = f'<img src="{html.escape(a["src"])}" alt="{html.escape(a.get("alt", ""))}">'
                if a.get("url"):
                    img = f'<a href="{html.escape(a["url"])}">{img}</a>'
                return f"<figure>{img}</figure>"
            if name in ("et_pb_video", "et_pb_video_slider_item") and a.get("src"):
                return embed_html(a["src"])
            if name == "et_pb_button" and a.get("button_url"):
                return f'<p><a class="button" href="{html.escape(a["button_url"])}">{html.escape(a.get("button_text", "Link"))}</a></p>'
            if name == "et_pb_gallery" and a.get("gallery_ids"):
                figs = []
                for mid in a["gallery_ids"].split(","):
                    md = self.media(int(mid.strip()))
                    if md.get("source_url"):
                        figs.append(f'<figure><img src="{html.escape(md["source_url"])}" alt="{html.escape(md.get("alt_text", ""))}"></figure>')
                return f'<div class="gallery">{"".join(figs)}</div>'
            return ""  # layout wrappers (section, row, column, text, code...) carry no content

        # WordPress wraps shortcodes in <p>…</p>, which unbalances the HTML once
        # the shortcodes become <div>s. Drop paragraph tags that touch a shortcode.
        raw = re.sub(r"<p>\s*(?=\[/?et_pb_)", "", raw)
        raw = re.sub(r"(\[/?et_pb_[^\]]*\])\s*</p>", r"\1", raw)
        out = SHORTCODE.sub(repl, raw)
        # stray paragraph wrappers left around removed shortcodes
        out = re.sub(r"<p>\s*</p>", "", out)
        return out

    def run(self):
        cats = {c["id"]: c["slug"] for c in self.all("categories", _fields="id,slug")}
        posts = self.all("posts", _fields="id,slug,date,link,title,categories,content,featured_media,excerpt")
        print(f"WordPress: {len(posts)} posts")
        outdir = SRC / "posts"
        outdir.mkdir(parents=True, exist_ok=True)
        for p in posts:
            body_html = self.divi_to_html(p["content"]["rendered"])
            md = to_markdown(body_html)
            date = p["date"]
            dt = datetime.fromisoformat(date)
            slug = p["slug"]
            fm = {
                "title": html.unescape(p["title"]["rendered"]),
                "date": dt.strftime("%Y-%m-%d"),
                "permalink": f"/{dt:%Y}/{dt:%m}/{slug}/",
                "categories": [cats.get(c, str(c)) for c in p.get("categories", []) if cats.get(c) != "uncategorized"],
                "image": self.media(p.get("featured_media")).get("source_url"),
                "summary": plain_summary(body_html),
                "original_url": p["link"],
            }
            path = outdir / f"{dt:%Y-%m-%d}-{slug}.md"
            path.write_text(front_matter(fm) + md, encoding="utf-8")
            print(f"  wrote {path.relative_to(ROOT)}")

        pdir = SRC / "pages"
        pdir.mkdir(parents=True, exist_ok=True)
        for slug, new_url in WP_PAGES.items():
            pages, _ = self.api("pages", slug=slug, _fields="slug,link,title,content,date")
            if not pages:
                print(f"  ! page {slug} not found", file=sys.stderr)
                continue
            pg = pages[0]
            body_html = self.divi_to_html(pg["content"]["rendered"])
            fm = {
                "title": html.unescape(pg["title"]["rendered"]),
                "permalink": new_url,
                "summary": plain_summary(body_html),
                "original_url": pg["link"],
            }
            path = pdir / f"{new_url.strip('/') or slug}.md"
            path.write_text(front_matter(fm) + to_markdown(body_html), encoding="utf-8")
            print(f"  wrote {path.relative_to(ROOT)}")


# ---------------------------------------------------------------- Squarespace

class Squarespace:
    def __init__(self, base: str, collection: str, getter=fetch_json):
        self.base = base.rstrip("/")
        self.collection = collection
        self.get = getter

    def items(self):
        url = f"{self.base}{self.collection}?format=json"
        out = []
        while url:
            data, _ = self.get(url)
            out.extend(data.get("items", []))
            pg = data.get("pagination") or {}
            nxt = pg.get("nextPageUrl") if pg.get("nextPage") else None
            url = (self.base + nxt + ("&" if "?" in nxt else "?") + "format=json") if nxt else None
        return out

    def run(self):
        items = self.items()
        print(f"Squarespace: {len(items)} posts")
        outdir = SRC / "coaching" / "posts"
        outdir.mkdir(parents=True, exist_ok=True)
        for it in items:
            dt = datetime.fromtimestamp((it.get("publishOn") or it.get("addedOn")) / 1000, tz=timezone.utc)
            slug = it["urlId"].strip("/").split("/")[-1]
            body_html = it.get("body") or ""
            fm = {
                "title": html.unescape(it["title"]),
                "date": dt.strftime("%Y-%m-%d"),
                "permalink": f"/coaching/blog/{slug}/",
                "topics": list(it.get("categories") or []) + list(it.get("tags") or []),
                "image": it.get("assetUrl"),
                "summary": plain_summary(it.get("excerpt") or body_html),
                "original_url": self.base + (it.get("fullUrl") or f"{self.collection}/{slug}"),
            }
            path = outdir / f"{dt:%Y-%m-%d}-{slug}.md"
            path.write_text(front_matter(fm) + to_markdown(body_html), encoding="utf-8")
            print(f"  wrote {path.relative_to(ROOT)}")


# ---------------------------------------------------------------- images

REMOTE_IMG = re.compile(
    r"https?://(?:erinrobinson\.info/wp-content/uploads|images\.squarespace-cdn\.com|static1\.squarespace\.com/static)"
    r"/[^\s\"')<>\]]+"
)
IMG_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".avif"}


def local_name(url: str) -> str:
    path = urllib.parse.urlparse(url).path
    base = urllib.parse.unquote(path.rsplit("/", 1)[-1]) or "image"
    stem, dot, ext = base.rpartition(".")
    if not dot:
        stem, ext = base, "jpg"
    stem = re.sub(r"[^A-Za-z0-9_-]+", "-", stem).strip("-")[:60] or "image"
    h = hashlib.sha1(path.encode()).hexdigest()[:8]
    return f"{h}-{stem}.{ext.lower()}"


def localize_images(downloader=fetch):
    dest_dir = SRC / "assets" / "img" / "imported"
    dest_dir.mkdir(parents=True, exist_ok=True)
    files = [p for p in SRC.rglob("*") if p.suffix in {".md", ".njk", ".html", ".json"} and p.is_file()]
    done: dict[str, str] = {}
    failed = 0
    for f in files:
        text = f.read_text(encoding="utf-8")
        urls = set(REMOTE_IMG.findall(text))
        if not urls:
            continue
        for url in sorted(urls, key=len, reverse=True):
            clean = url.split("?")[0]
            ext = Path(urllib.parse.urlparse(clean).path).suffix.lower()
            if ext and ext not in IMG_EXT:
                continue  # PDFs, videos etc. linked from posts: leave the link alone
            if clean not in done:
                name = local_name(clean)
                target = dest_dir / name
                if not target.exists():
                    dl = clean + ("?format=2500w" if "squarespace" in clean else "")
                    try:
                        data, _ = downloader(dl)
                    except RuntimeError:
                        try:
                            data, _ = downloader(clean)
                        except RuntimeError as e:
                            print(f"  ! {e}", file=sys.stderr)
                            failed += 1
                            continue
                    target.write_bytes(data)
                    print(f"  saved {target.relative_to(ROOT)}")
                done[clean] = f"/assets/img/imported/{name}"
            text = text.replace(url, done[clean])
        f.write_text(text, encoding="utf-8")
    print(f"Images: {len(done)} local, {failed} failed")
    return failed


def main(argv):
    what = argv[1] if len(argv) > 1 else "all"
    if what in ("all", "wordpress"):
        WordPress(WP_BASE).run()
    if what in ("all", "squarespace"):
        Squarespace(SQ_BASE, SQ_COLLECTION).run()
    if what in ("all", "images"):
        if localize_images():
            print("Some images failed; re-run `images` to retry.", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv)
