"""Download images that posts load from other websites, save them under
src/assets/xposts/<host>/..., and point the posts at the saved copies.
Run from the repo root. Images wider than 1600px are resized."""
import glob, io, os, re, sys, urllib.parse, urllib.request
from PIL import Image

POSTS = glob.glob("src/posts/*.md")
ROOT = "src/assets/xposts"
IMG = re.compile(r'(!\[[^\]]*\]\()(https?://[^)]+)(\))|(<img[^>]*?src=")(https?://[^"]+)(")')

def local_path(url):
    p = urllib.parse.urlparse(url)
    path = urllib.parse.unquote(p.path).lstrip("/")
    path = re.sub(r"[^A-Za-z0-9._/-]+", "-", path)
    return os.path.join(ROOT, p.netloc, path)

def fetch(url):
    req = urllib.request.Request(url.replace(" ", "%20"), headers={"User-Agent": "Mozilla/5.0 (site archive)"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def save(data, dest):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    try:
        im = Image.open(io.BytesIO(data))
        if not getattr(im, "is_animated", False) and im.width > 1600:
            im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
            buf = io.BytesIO()
            fmt = (im.format or Image.open(io.BytesIO(data)).format or "PNG")
            if fmt.upper() in ("JPEG", "JPG"):
                im.convert("RGB").save(buf, "JPEG", quality=85, optimize=True)
            else:
                im.save(buf, fmt, optimize=True)
            data = buf.getvalue()
    except Exception:
        pass  # not an image Pillow can read; keep the bytes as they are
    with open(dest, "wb") as f:
        f.write(data)

done, failed = {}, []
for f in POSTS:
    text = open(f, encoding="utf-8").read()
    for m in IMG.finditer(text):
        url = m.group(2) or m.group(5)
        if url in done or url in failed:
            continue
        dest = local_path(url)
        if not os.path.splitext(dest)[1]:
            dest += ".png"
        try:
            if not os.path.exists(dest):
                save(fetch(url), dest)
            done[url] = "/" + os.path.relpath(dest, "src").replace(os.sep, "/")
        except Exception as e:
            failed.append(url)
            print(f"FAILED {url}: {e}")

changed = 0
for f in POSTS:
    text = open(f, encoding="utf-8").read()
    new = IMG.sub(lambda m: (m.group(1) + done[m.group(2)] + m.group(3)) if m.group(2) in done
                  else (m.group(4) + done[m.group(5)] + m.group(6)) if m.group(5) in done else m.group(0), text)
    if new != text:
        open(f, "w", encoding="utf-8").write(new)
        changed += 1

print(f"Saved {len(done)} images, {len(failed)} failed, {changed} posts updated")
if failed:
    print("Still loading from the original site:")
    print("\n".join(failed))
