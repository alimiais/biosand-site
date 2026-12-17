# BioSAND

Preliminary public website for BIO SAND LLC, a Saudi biotechnology and medical-AI company in Riyadh. Arabic is the primary language. English is a full parallel version.

The pages are static files. Nothing here depends on a particular host, so the same build can be published on GitHub Pages or copied to any other static host.

## Pages

| Arabic | English | |
| --- | --- | --- |
| `/` | `/en/` | Home |
| `/about/` | `/en/about/` | About: vision, mission, story, principles |
| `/divisions/` | `/en/divisions/` | The three divisions |
| `/divisions/gensand/` | `/en/divisions/gensand/` | GenSAND, genomics and precision diagnostics |
| `/divisions/aisand/` | `/en/divisions/aisand/` | AiSAND, medical AI |
| `/divisions/prosand/` | `/en/divisions/prosand/` | ProSAND, proteins and biomanufacturing |
| `/commitments/` | `/en/commitments/` | Data, consent, quality, compliance |
| `/contact/` | `/en/contact/` | Contact |
| `/privacy/` | `/en/privacy/` | Privacy |
| `/terms/` | `/en/terms/` | Terms |

There is no leadership page and no careers page in this version.

Every page has a language switch to its counterpart. Internal links are relative, so the site works at `https://alimiais.github.io/biosand-site/` and, later, at the root of a custom domain.

## Edit the text

Wording lives in [`src/content.py`](src/content.py). Each page has an `ar` block and an `en` block. Keep them aligned, and keep the division order GenSAND, AiSAND, ProSAND.

Placeholders and the public URL live in [`src/config.py`](src/config.py):

- `EMAIL` — shown as `[البريد الإلكتروني]` / `[Email]` until a real mailbox exists. When both values are replaced with the same `name@domain` address, the contact form opens a draft in the visitor’s mail app.
- `NATIONAL_ADDRESS` — `[العنوان الوطني]` / `[National address]`.
- `CR_NUMBER` — `[رقم السجل التجاري]` / `[Commercial registration number]`. The registration **date** (25 August 2026) is already in the page copy. The number is not.
- `SITE_ORIGIN` — leave empty for now. Set it to the confirmed public origin, with no trailing slash, when canonical and Open Graph URLs should be absolute. Example: `https://biosand.sa`.

Do not invent an email, phone number, street address, commercial-registration number, client, partner, certificate, or person’s name. Manufacturing is described as planned. A regulatory sandbox is not an approval. The site does not say which AiSAND module came first.

Layout and colour are in [`src/css/site.css`](src/css/site.css). Behaviour for the menu and the contact form is in [`src/js/site.js`](src/js/site.js).

Brand colours, used as these exact hex values: Cloud White `#F7F6FF`, Spirit Mist `#EEEDFE`, Ruh Purple `#A89CFF`, Riyadh Gold `#C9A84C`, Soul Deep `#1C1C3A`, and `#7A7A9A` for rules and borders. The navbar, footer, and division marks use the official lockups. Headings use Noto Kufi Arabic, body text uses Noto Sans Arabic, and Latin letters and Western digits use Plus Jakarta Sans. The files are self-hosted under the SIL Open Font License (`src/fonts/OFL.txt`, `src/fonts/OFL-Noto-Jakarta.txt`). Digits on the site are Western 0–9.

Photographs in `src/img/` are illustrative concepts. They are not premises, staff, or a working plant. The home hero uses `hq` (an architectural concept of a building, labeled as such). GenSAND uses `lab`, AiSAND uses `imaging`, and ProSAND uses `proteins`. The About page also shows `riyadh`. Link previews use `src/img/og-cover-v3.jpg` (1200×630). Official lockups live in `src/img/logos/` as WebP with a PNG fallback.

## Build

```bash
python3 build.py
python3 tests/check_site.py
python3 -m http.server -d dist 8000
```

`build.py` uses only the Python standard library. It writes `dist/` (gitignored). Edit `src/`, then rebuild. Do not edit `dist/` by hand.

## GitHub Pages

The workflow [`.github/workflows/pages.yml`](.github/workflows/pages.yml) builds the site on every pull request. On a push to `main` it also uploads `dist/` and deploys it with `actions/deploy-pages`.

In the repository settings, set **Pages → Build and deployment → Source** to **GitHub Actions** before the first deploy. The project site is then served at `https://alimiais.github.io/biosand-site/`. The build does not call the Pages API, so a pull request can pass before that setting exists.

## Custom domain later

Do not add a `CNAME` file yet.

When the hostname is confirmed (internal notes mention `biosand.sa` as a candidate; confirm it before using it):

1. Add a `CNAME` file at the root of the **published** site containing only the hostname, for example `biosand.sa`. On GitHub Pages the usual way is **Settings → Pages → Custom domain**, which writes that file for the deployment. This repository does not contain a `CNAME` file in the first version, and the build does not create one.
2. Set `SITE_ORIGIN` in `src/config.py` to `https://` plus that hostname, with no trailing slash, and rebuild so canonical and Open Graph URLs are absolute.
3. Point DNS as the host’s own documentation describes. Relative links do not need to change.
