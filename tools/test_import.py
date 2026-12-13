#!/usr/bin/env python3
"""Offline test of the importer against fixtures shaped like the real API responses.

    python3 tools/test_import.py /some/empty/dir

Copies nothing from the network; writes Markdown into <dir>/src so the real
src/ folder is left alone.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import import_content as ic  # noqa: E402

FIX = Path(__file__).parent / "fixtures"


def wp_getter(url):
    if "/categories" in url:
        return json.loads((FIX / "wp_categories.json").read_text()), {"X-WP-TotalPages": "1"}
    if "/posts" in url:
        return json.loads((FIX / "wp_posts.json").read_text()), {"X-WP-TotalPages": "1"}
    if "/pages" in url:
        return [], {}
    if "/media/" in url:
        mid = url.split("/media/")[1].split("?")[0]
        return {"source_url": f"https://erinrobinson.info/wp-content/uploads/2022/04/gallery-{mid}.jpg", "alt_text": f"Piece {mid}"}, {}
    raise AssertionError(url)


def sq_getter(url):
    return json.loads((FIX / "sq_blog.json").read_text()), {}


def fake_download(url):
    return b"\x89PNG fake", {}


def main():
    out = Path(sys.argv[1]).resolve()
    ic.SRC = out / "src"
    ic.ROOT = out
    (ic.SRC).mkdir(parents=True, exist_ok=True)
    ic.WordPress("https://erinrobinson.info", getter=wp_getter).run()
    ic.Squarespace("https://openscienceleadershipcoaching.com", "/blog", getter=sq_getter).run()
    ic.localize_images(downloader=fake_download)


if __name__ == "__main__":
    main()
