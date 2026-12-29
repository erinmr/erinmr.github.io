# Rules for working on this site

This is Erin Robinson's personal site, erinrobinson.info. It is built with Eleventy and published by GitHub Pages from the main branch.

## Before changing anything

- Never push, commit to main, or open a pull request without Erin's yes. First say what will change, which files, and what a visitor will see differently. Then wait.
- Ask before any browser step that changes something.
- After editing, run `npx eleventy` and confirm it builds with no errors before proposing a push.
- Write commit messages that name the pages changed and what changed on them.

## What the site is for

- It is her research home and the place she publishes. The main readers are funders and universities, not clients.
- Her consulting runs into her research. Don't split them into separate sites or sections that suggest two careers.
- Teaching and training, facilitation, coaching, strategy and grant writing are shown as skills she has.

## Structure

- Menu: About, Research, Publications, Work with me, Teaching, Blog. Facilitation sits under About at `/about/facilitation/`.
- Home page order: name, title and affiliation, one research line; headshot; research interest bullets; a small set of current projects; recent publications and presentations. CV link, ORCID and Scholar go in the footer.
- No art on the home page. Her art belongs under Research, as research through making.
- Facilitation holds workshops organized, community event leadership and conference sessions convened. Talks holds talks only.

## Content

- Every entry carries collaborators, dates and credit, so colleagues who look see themselves.
- Award names are spelled as on her CV.
- The contact address is erin@metadatagamechangers.com.
- Roles that have ended show their end year and leave "Current roles".
- A talk that has happened is dated, not listed as upcoming.
- Cross-posts keep their CC BY 4.0 link and a list of changes. The footer's CC BY-NC notice does not apply to them.
- Old WordPress URLs must keep working. Add a line to `src/_data/redirects.json` when a page moves.

## Where things live

- `src/_data/talks.json`, `publications.json`, `events.json`, `featured.json`: the lists behind Talks, Publications, Facilitation and the home page. Add entries here instead of writing them into page templates.
- `src/_data/site.json`: menu, footer links, email.
- `src/about.md`, `src/cv.md`, `src/teaching.md`: page text.
- `src/assets/css/site.css`: all styling.

## Writing and look

- Plain, direct sentences. No inflated adjectives and no praise of her work.
- Keep the green. Use her own photographs.
