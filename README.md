# doctorbiscotti.com

Static waitlist site for Doctor Biscotti. 20 indexable pages plus a sign-up handler.

## Layout
- `public_html/`  the finished site. Upload this folder's contents to the domain's web root.
- `pages.py`      all page copy. Edit text here.
- `build.py`      rebuilds `public_html/` from `pages.py` and `static/`. Run `python3 build.py`.
- `static/`       files copied as-is: CSS, images, `_headers`, favicon.
- `static/_worker.js` the sign-up handler.

## Hosting (Cloudflare Pages)
- Build command: none. Output folder: `public_html`.
- `static/_worker.js` handles the sign-up form at `/subscribe`.
- It needs a KV namespace bound to the Pages project under the name `DBLIST`.
- To change the site: edit `pages.py`, run `python3 build.py`, commit and push.

## Where sign-ups go
Each address is saved in the Cloudflare KV namespace bound as `DBLIST`. Key: the email.
Value: signed_up_utc and source page. Duplicates are skipped. Nothing is stored in the web folder.

## After launch day one
- Create the `hello@doctorbiscotti.com` mailbox (the site links to it).
- Add the site to Google Search Console and Bing Webmaster Tools, and submit `/sitemap.xml`.
- Point the Instagram and Facebook profiles at the site.

## Search and AI crawler setup already in place
- One canonical address per page, https and no www.
- Unique title, description, single H1 and breadcrumb on every page.
- Structured data: Organization, WebSite, WebPage, BreadcrumbList, Product (flavors), FAQPage, Article (guides).
- `sitemap.xml`, `robots.txt` open to search engines and AI crawlers, and `llms.txt` summarising the brand.
- Share image and Open Graph tags for social previews.

## Traffic report
- The site worker (`static/_worker.js`) counts each page view with no cookies: one small record per view in the same KV namespace as the list (keys start `v:`; daily summaries start `s:`; list sign-ups are the keys with an `@`). No IP address is stored, only a short one-day hash. Counting is capped per day so a bot flood cannot use up the storage allowance the sign-up form needs.
- `/api/traffic` returns the totals, only to this repo's GitHub workflow (GitHub identity token, audience `doctorbiscotti-traffic`; no stored secret).
- `.github/workflows/traffic.yml` saves `data/traffic_live.json` to the `traffic-data` branch daily and on demand.
- `tools/report_email.py traffic_live.json out_dir` builds the email, charts, PDF and manifest. A scheduled task emails it on the 1st and 15th.
