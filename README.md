# erinrobinson.info

One static site that replaces both **erinrobinson.info** (WordPress/Divi) and **openscienceleadershipcoaching.com** (Squarespace). Built with [Eleventy](https://www.11ty.dev/), hosted free on GitHub Pages.

Content is Markdown in `src/`. Edit a file, commit, and GitHub rebuilds the site in about a minute.

## What's where

| Path | What it is |
|---|---|
| `src/index.njk` | Home page |
| `src/about.md`, `src/cv.md` | About and CV pages |
| `src/coaching/index.njk` | Coaching page (merged from the Squarespace home, About Erin, Work Together and Contact pages) |
| `src/posts/` | Posts from erinrobinson.info, filled by the importer |
| `src/coaching/posts/` | Posts from the coaching blog, filled by the importer |
| `src/pages/` | WordPress pages pulled by the importer (currently the Dissertation page) |
| `src/_data/site.json` | Nav, footer links, emails, booking link |
| `src/_data/catalog.json` | Portfolio categories (Projects, Talks, Coursework, Art, Past, Blog) |
| `src/_data/redirects.json` | Old URL → new URL redirects |
| `src/assets/css/site.css` | All styling |
| `tools/import_content.py` | One-time importer for both old sites |
| `coaching-redirect/` | Tiny separate site for openscienceleadershipcoaching.com (see step 5) |

Old WordPress URLs keep working: posts stay at `/YYYY/MM/slug/`, categories at `/category/portfolio/art/` and so on.
