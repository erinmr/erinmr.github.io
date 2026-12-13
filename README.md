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

## Setup, in order

**The import has to happen before the domains move.** Once DNS points at GitHub, the WordPress and Squarespace servers are no longer reachable at those addresses.

1. **Create the repo.** New GitHub repo (`erinmr/erinmr.github.io`, the user-site repo), push this folder to `main`.
2. **Turn on Pages.** Repo → Settings → Pages → Source: **GitHub Actions**.
3. **Import the old content.** Actions tab → *Import old content* → Run workflow (`all`). It pulls every post from both sites through their public APIs, converts them to Markdown, downloads every image into `src/assets/img/imported/`, commits, and redeploys. It also downloads the photos used on the About and Coaching pages.
   - If the run can't reach a site, run it on your own computer instead: `pip install -r tools/requirements.txt && python3 tools/import_content.py all`, then commit and push.
   - Check the result at `https://erinmr.github.io/<repo>/` before touching DNS. Posts with Divi galleries, videos and embedded Google Slides are the ones to eyeball.
4. **Move erinrobinson.info.** Settings → Pages → Custom domain: `erinrobinson.info`, then at your DNS host replace the WordPress records with GitHub's:
   - `A` records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` for `www`: `erinmr.github.io`
   - Tick **Enforce HTTPS** once the certificate is issued (can take up to an hour).
   - Leave any `MX` / email records alone.
5. **Move openscienceleadershipcoaching.com** (if you keep the domain). Two options:
   - *Free, exact redirects:* put the contents of `coaching-redirect/` in its own repo, turn on Pages (deploy from branch `main`, root), set the custom domain to `openscienceleadershipcoaching.com`, and point that domain's DNS at GitHub the same way. Every old coaching URL lands on the matching page here.
   - *Simplest:* use your registrar's URL forwarding to send the whole domain to `https://erinrobinson.info/coaching/`.
   - **Email warning:** `Erin@openscienceleadershipcoaching.com` depends on that domain's MX records. If you let the domain lapse, that address stops working. The site now uses `erin@metadatagamechangers.com` for coaching (set in `src/_data/site.json`).
6. **Cancel WordPress hosting and Squarespace** after you've checked the live site.

## Editing

- **Featured work on the home page:** edit `src/_data/featured.json` (you can do it in GitHub's web editor). Each entry has a `title`, a short `kind` line (e.g. "Paper, 2025"), one sentence of `text`, a `url`, and an optional `image` path. The order in the file is the order on the page.

- New post: add `src/posts/2027-01-15-my-post.md` with front matter:
  ```yaml
  ---
  title: "My post"
  date: "2027-01-15"
  permalink: "/2027/01/my-post/"
  categories: ["blog"]
  summary: "One sentence for the listing pages."
  ---
  ```
  Use `categories: ["portfolio", "talks"]` (or `art`, `coursework`, `projects`) for portfolio items.
- Images: drop them in `src/assets/img/` and reference `/assets/img/name.jpg`.
- Preview locally: `npm install` then `npm start` → http://localhost:8080.
- After you start editing imported posts, don't re-run the importer with `all`/`wordpress`/`squarespace`: it overwrites those files. `images` is always safe.

## Text carried over as-is that is out of date

I moved the wording from both sites without rewriting it. These lines no longer match where you are; they're yours to update:

- `src/about.md`: "I am pursuing a Ph.D." and "I am a 2nd year Ph.D. student" (PhD finished Nov 2025)
- `src/about.md`: "I am currently leading two projects: NASA Openscapes … FAIR Island Project"
- `src/about.md`: nothing yet on iPlaces Alliance, the NYU Indigenous Data Law Lab fellowship, CU Boulder, ISP teaching or OpenAQ
- `src/coaching/index.njk`: the coaching about paragraph is from 2020–21; check whether you're taking coaching clients and whether the Doodle link still works
- Home page section blurbs (`src/index.njk`) are short placeholder lines I wrote for navigation. Replace them with your own.

## What didn't come over

- WordPress comments (one post had a comment)
- The Squarespace newsletter form (it was never connected to storage, so it wasn't collecting anything)
- Squarespace cart
