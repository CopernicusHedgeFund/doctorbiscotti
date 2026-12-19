#!/usr/bin/env python3
"""Builds the static Doctor Biscotti site into ./public_html. Run: python3 build.py"""
import json, os, html, shutil
from pages import PAGES, FLAVORS, GUIDES, FAQS

BASE = "https://doctorbiscotti.com"
TODAY = "2026-12-01"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public_html")

ORG = {
    "@type": "Organization", "@id": BASE + "/#org", "name": "Doctor Biscotti",
    "url": BASE + "/", "logo": BASE + "/assets/logo.png",
    "description": "Doctor Biscotti makes small-batch, twice-baked biscotti in Colorado: almond, vanilla orange and classic vanilla, each piece individually wrapped.",
    "foundingLocation": {"@type": "Place", "name": "Vail, Colorado"},
    "sameAs": ["https://www.instagram.com/doctorbiscotti/", "https://www.facebook.com/doctorbiscotti"],
}
SITE = {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Doctor Biscotti",
        "publisher": {"@id": BASE + "/#org"}, "inLanguage": "en-US"}

NAV = [("/biscotti/", "Biscotti"), ("/our-story/", "Our Story"), ("/guides/", "Guides"), ("/faq/", "FAQ")]


def esc(s):
    return html.escape(s, quote=True)


def signup(source, heading="Get on the Doctor’s List"):
    return f"""<section class="list" id="list" aria-labelledby="list-h-{source}">
<h2 id="list-h-{source}">{heading}</h2>
<p>Be first to order when we launch in spring 2027, with a launch-day discount for list members.</p>
<form class="signup" action="/subscribe" method="post">
<input type="hidden" name="source" value="{source}">
<p class="hp" aria-hidden="true"><label>Leave this empty <input type="text" name="website" tabindex="-1" autocomplete="off"></label></p>
<label for="email-{source}">Email address</label>
<div class="row"><input id="email-{source}" type="email" name="email" required autocomplete="email" placeholder="you@example.com">
<button type="submit">Join the list</button></div>
<p class="fine">We’ll only email you about the Doctor Biscotti launch. Unsubscribe any time. See our <a href="/privacy/">privacy policy</a>.</p>
</form>
</section>"""


MASCOT_DEF = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="doc" overflow="visible"><g fill="none" stroke="#1F2A44" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M118 262c-26-10-40 14-32 40 6 20 22 30 38 26" fill="#F4EFE6"/><path d="M442 262c26-10 40 14 32 40-6 20-22 30-38 26" fill="#F4EFE6"/><path d="M124 430V250c0-96 68-150 156-150s156 54 156 150v180" fill="#F4EFE6"/><path d="M112 268c-22-70-6-150 52-194 20-16 44-10 52 6 22-40 78-56 118-34 22-14 56-6 66 18 52 26 74 110 50 204-8-40-22-74-48-96-26 14-58 20-92 16-44-4-84-16-118-40-34 24-62 66-80 120z" fill="#FBF7EF"/><path d="M216 80c-8 26 2 50 22 66M334 46c-14 24-10 54 8 76M400 64c-2 30 12 54 34 70M164 96c-6 30 0 56 16 78" stroke-width="5"/><path d="M176 262c22-18 50-18 70-4M314 258c20-14 48-14 70 4" stroke-width="9"/><path d="M190 300c10-12 34-12 44 0M326 300c10-12 34-12 44 0" stroke-width="7"/><circle cx="212" cy="304" r="7" fill="#1F2A44" stroke="none"/><circle cx="348" cy="304" r="7" fill="#1F2A44" stroke="none"/><path d="M166 318c8 6 16 8 24 8M394 318c-8 6-16 8-24 8" stroke-width="4"/><path d="M272 300c-6 30-16 50-10 62 6 8 30 8 36 0" stroke-width="6"/><path d="M280 372c-30-18-78-10-104 26 34 14 76 12 104-6 28 18 70 20 104 6-26-36-74-44-104-26z" fill="#FBF7EF"/><path d="M220 388c10 6 22 8 34 6M340 388c-10 6-22 8-34 6" stroke-width="4"/></g></symbol></svg>"""


def face(cls, label=None):
    a11y = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="70 20 420 410" {a11y}><use href="#doc"/></svg>'


def box(f, small=False):
    badge = '<p class="pkg-badge">Made without nuts</p>' if f["nutfree"] else '<p class="pkg-small">8 individually wrapped</p>'
    cls = "pkg small" if small else "pkg"
    return f"""<div class="{cls}" role="img" aria-label="Doctor Biscotti {esc(f['rx'])} box: {esc(f['name'])}">
<div class="pkg-in"><p class="pkg-rx">{f['rx']}</p>{face("pkg-face")}<p class="pkg-doc">DOCTOR</p>
<p class="pkg-name" style="color:{f['color']}">Biscotti</p>
<p class="pkg-band" style="background:{f['color']}">{esc(f['name'])}</p>{badge}</div></div>"""


def crumbs_ld(crumbs):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p} for i, (p, n) in enumerate(crumbs)]}


def render(path, title, desc, body, crumbs=None, extra_ld=None, noindex=False, og_type="website"):
    url = BASE + path
    graph = [ORG, SITE, {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title,
                         "description": desc, "isPartOf": {"@id": BASE + "/#site"}, "inLanguage": "en-US",
                         "dateModified": TODAY}]
    crumb_html = ""
    if crumbs:
        graph.append(crumbs_ld(crumbs))
        parts = [f'<a href="{p}">{esc(n)}</a>' for p, n in crumbs[:-1]] + [f'<span aria-current="page">{esc(crumbs[-1][1])}</span>']
        crumb_html = '<nav class="crumbs" aria-label="Breadcrumb">' + " <span aria-hidden=\"true\">/</span> ".join(parts) + "</nav>"
    graph += extra_ld or []
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    nav = "".join(f'<a href="{p}"{" aria-current=\"page\"" if path.startswith(p) else ""}>{n}</a>' for p, n in NAV)
    robots = "noindex, follow" if noindex else "index, follow, max-image-preview:large, max-snippet:-1"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Doctor Biscotti">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1F2A44">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;600&display=swap">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{MASCOT_DEF}
<header class="top">
<a class="brand" href="/" aria-label="Doctor Biscotti home">{face("brand-face")}<span class="brand-doc">DOCTOR</span> <span class="brand-name">Biscotti</span><sup>™</sup></a>
<nav aria-label="Main">{nav}<a class="cta" href="/#list">Join the list</a></nav>
</header>
<main id="main">
{crumb_html}
{body}
</main>
<footer class="foot">
<p class="foot-brand">Doctor Biscotti™</p>
<p>Twice-baked biscotti from Vail, Colorado. Launching spring 2027.</p>
<nav aria-label="Footer"><a href="/biscotti/">Biscotti</a><a href="/our-story/">Our Story</a><a href="/guides/">Guides</a><a href="/faq/">FAQ</a><a href="/privacy/">Privacy</a><a href="mailto:hello@doctorbiscotti.com">Contact</a><a href="https://www.instagram.com/doctorbiscotti/" rel="me">Instagram</a><a href="https://www.facebook.com/doctorbiscotti" rel="me">Facebook</a></nav>
<p class="fine">© 2026 Doctor Biscotti. DOCTOR BISCOTTI is a trademark of its owner. Doctor Biscotti is a cookie, not a medical product, and makes no health claims except that it is delicious and may improve your day!</p>
</footer>
</body>
</html>
"""


def write(path, content):
    fp = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/"):
        fp = os.path.join(fp, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


PITCH = {
    "what-is-biscotti": "Doctor Biscotti is biscotti made the proper way: baked twice until it is crisp all the way through.",
    "biscotti-vs-cantucci": "Doctor Biscotti takes the best of both: the crunch of Tuscan cantucci with a slightly more tender, American-style bite.",
    "how-to-eat-biscotti": "Doctor Biscotti is made for dunking. It soaks up coffee and holds together in the cup.",
    "how-long-does-biscotti-last": "Doctor Biscotti is made to stay fresh for months, far longer than homemade.",
    "biscotti-without-nuts": "Two of our three flavors are made without nuts, so there is a Doctor Biscotti for people who skip them.",
    "individually-wrapped-biscotti": "Every Doctor Biscotti is sealed in its own wrapper, so the last one in the box is as crisp as the first.",
    "biscotti-and-coffee": "Doctor Biscotti was named in a coffee shop, and all three flavors are made to go with a cup.",
    "biscotti-gift-ideas": "A box of Doctor Biscotti is an easy gift: 8 individually wrapped pieces that travel well and keep for months.",
    "christmas-biscotti-gifts": "Doctor Biscotti is built to be given: three flavors, each piece in its own wrapper, in a box that already looks like a present.",
    "how-to-pronounce-biscotti": "However you say it, Doctor Biscotti is the same thing: a crisp, twice-baked cookie made to go with coffee.",
    "why-are-biscotti-so-hard": "Doctor Biscotti is crisp, not tooth-breaking. A little olive oil in the dough gives it a clean snap that softens nicely in coffee.",
    "chocolate-dipped-biscotti": "Two Doctor Biscotti flavors are dipped in dark chocolate on the base, so you get chocolate in every bite and clean fingers.",
}

WHY = """<section class="story-teaser" aria-labelledby="why-db">
<h2 id="why-db">Why Doctor Biscotti</h2>
<p>{pitch}</p>
<ul>
<li><strong>Twice-baked and crisp:</strong> made to dunk without falling apart.</li>
<li><strong>Individually wrapped:</strong> 8 to a box, each piece sealed on its own.</li>
<li><strong>Made to stay fresh for months:</strong> baked extra dry and sealed, with a best-by date on every box.</li>
<li><strong>Simple ingredients:</strong> organic flour, cane sugar and eggs, real vanilla and olive oil. No artificial flavors.</li>
<li><strong>Three flavors:</strong> <a href="/biscotti/almond-dark-chocolate/">Almond &amp; Dark Chocolate</a>, <a href="/biscotti/vanilla-orange-dark-chocolate/">Vanilla Orange &amp; Dark Chocolate</a> and <a href="/biscotti/classic-vanilla/">Classic Vanilla</a>. Two are made without nuts.</li>
<li><strong>A real story:</strong> <a href="/our-story/">named for my dad</a>, the original Doctor Biscotti.</li>
</ul>
</section>"""

def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(os.path.dirname(OUT), "static"), OUT)
    urls = []

    # Home
    boxes = "".join(f'<a class="flavor" href="/biscotti/{f["slug"]}/">{box(f)}<h3>{esc(f["name"])}</h3><p>{esc(f["short"])}</p></a>' for f in FLAVORS)
    guides = "".join(f'<li><a href="/guides/{g["slug"]}/">{esc(g["h1"])}</a></li>' for g in GUIDES)
    home = PAGES["home"]["body"].replace("{{SIGNUP_TOP}}", signup("home-top")).replace("{{BOXES}}", boxes).replace("{{FACE}}", face("teaser-face")) \
        .replace("{{GUIDES}}", guides).replace("{{SIGNUP_BOTTOM}}", signup("home-bottom", "Ready when the first batch is"))
    home += """<script>if(location.search.indexOf('signup=invalid')>-1){var f=document.querySelector('.signup');if(f){var p=document.createElement('p');p.setAttribute('role','alert');p.className='err';p.textContent='That email address did not look right. Please check it and try again.';f.insertBefore(p,f.firstChild);}}</script>"""
    write("/", render("/", PAGES["home"]["title"], PAGES["home"]["desc"], home))
    urls.append("/")

    # Biscotti collection
    cards = "".join(f'<a class="flavor" href="/biscotti/{f["slug"]}/">{box(f)}<h2>{esc(f["rx"])} · {esc(f["name"])}</h2><p>{esc(f["short"])}</p></a>' for f in FLAVORS)
    body = PAGES["biscotti"]["body"].replace("{{CARDS}}", cards) + signup("biscotti")
    item_list = {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/biscotti/{f['slug']}/", "name": f["name"] + " Biscotti"} for i, f in enumerate(FLAVORS)]}
    write("/biscotti/", render("/biscotti/", PAGES["biscotti"]["title"], PAGES["biscotti"]["desc"], body, [("/", "Home"), ("/biscotti/", "Biscotti")], [item_list]))
    urls.append("/biscotti/")

    for f in FLAVORS:
        p = f"/biscotti/{f['slug']}/"
        facts = "".join(f"<tr><th scope=\"row\">{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in f["facts"])
        others = "".join(f'<li><a href="/biscotti/{o["slug"]}/">{esc(o["rx"])} · {esc(o["name"])}</a></li>' for o in FLAVORS if o is not f)
        body = f"""<article class="product">
<div class="product-head"><div>{box(f)}</div>
<div><p class="eyebrow">{f['rx']}</p><h1>{esc(f['h1'])}</h1>
<p class="lede">{esc(f['lede'])}</p>
<p><a class="btn" href="#list">Join the list for launch</a></p></div></div>
{f['body']}
<h2>At a glance</h2>
<table class="facts"><tbody>{facts}</tbody></table>
<h2>The other two flavors</h2><ul>{others}</ul>
</article>""" + signup(f["slug"])
        # No Product markup until the biscotti are actually for sale: Google requires a price (offers) or reviews with it.
        # When sales open, add it back with "offers" (price, priceCurrency, availability).
        write(p, render(p, f["title"], f["desc"], body, [("/", "Home"), ("/biscotti/", "Biscotti"), (p, f["name"])]))
        urls.append(p)

    # Story, privacy
    write("/our-story/", render("/our-story/", PAGES["story"]["title"], PAGES["story"]["desc"], PAGES["story"]["body"].replace("{{FACE}}", face("story-face", "Line drawing of Dr. Phil McKinley, the original Doctor Biscotti")) + signup("story"), [("/", "Home"), ("/our-story/", "Our Story")]))
    urls.append("/our-story/")
    write("/privacy/", render("/privacy/", PAGES["privacy"]["title"], PAGES["privacy"]["desc"], PAGES["privacy"]["body"], [("/", "Home"), ("/privacy/", "Privacy")]))
    urls.append("/privacy/")

    # FAQ
    qa = "".join(f"<section class=\"qa\"><h2>{esc(q)}</h2>{a}</section>" for q, a, _ in FAQS)
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": t}} for q, _, t in FAQS]}
    body = f"<article><h1>Doctor Biscotti FAQ</h1><p class=\"lede\">Straight answers about our biscotti, the launch and the name.</p>{qa}</article>" + signup("faq")
    write("/faq/", render("/faq/", PAGES["faq"]["title"], PAGES["faq"]["desc"], body, [("/", "Home"), ("/faq/", "FAQ")], [faq_ld]))
    urls.append("/faq/")

    # Guides
    glist = "".join(f'<li><a href="/guides/{g["slug"]}/"><strong>{esc(g["h1"])}</strong></a><br>{esc(g["desc"])}</li>' for g in GUIDES)
    body = f"<article><h1>Biscotti Guides</h1><p class=\"lede\">Plain-English answers to the questions people ask most about biscotti.</p><ul class=\"guide-list\">{glist}</ul></article>" + signup("guides")
    write("/guides/", render("/guides/", PAGES["guides"]["title"], PAGES["guides"]["desc"], body, [("/", "Home"), ("/guides/", "Guides")]))
    urls.append("/guides/")
    for g in GUIDES:
        p = f"/guides/{g['slug']}/"
        more = "".join(f'<li><a href="/guides/{o["slug"]}/">{esc(o["h1"])}</a></li>' for o in GUIDES if o is not g)
        body = f"""<article class="guide"><p class="eyebrow">Biscotti guide</p><h1>{esc(g['h1'])}</h1>
<p class="answer"><strong>Short answer:</strong> {g['answer']}</p>
{g['body']}
{WHY.format(pitch=PITCH[g['slug']])}
<h2>More biscotti guides</h2><ul>{more}</ul>
<p class="fine">Written by Doctor Biscotti. Last updated December 1, 2026.</p></article>""" + signup(g["slug"])
        art = {"@type": "Article", "headline": g["h1"], "description": g["desc"], "datePublished": TODAY, "dateModified": TODAY,
               "author": {"@id": BASE + "/#org"}, "publisher": {"@id": BASE + "/#org"}, "mainEntityOfPage": BASE + p,
               "image": BASE + "/assets/share.png"}
        write(p, render(p, g["title"], g["desc"], body, [("/", "Home"), ("/guides/", "Guides"), (p, g["h1"])], [art], og_type="article"))
        urls.append(p)

    # Thanks + 404 (not indexed)
    write("/thanks/", render("/thanks/", "You’re on the Doctor’s List | Doctor Biscotti", "Thanks for joining the Doctor Biscotti launch list.",
          "<article class=\"center\"><h1>You’re on the Doctor’s List</h1><p class=\"lede\">Thank you. We’ll email you once, when the first batch is ready to order.</p><p><a class=\"btn\" href=\"/biscotti/\">See the three flavors</a></p></article>", noindex=True))
    write("/404.html", render("/404.html", "Page not found | Doctor Biscotti", "That page isn’t here.",
          "<article class=\"center\"><h1>Page not found</h1><p class=\"lede\">That page isn’t here. Try the <a href=\"/\">home page</a> or the <a href=\"/biscotti/\">biscotti</a>.</p></article>", noindex=True))

    # sitemap, robots, llms.txt
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    write("/sitemap.xml", sm)
    bots = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
            "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended", "DuckDuckBot", "CCBot", "meta-externalagent"]
    robots = "# Doctor Biscotti welcomes search engines and AI assistants.\nUser-agent: *\nAllow: /\nDisallow: /subscribe\nDisallow: /thanks/\n\n" + "".join(
        f"User-agent: {b}\nAllow: /\nDisallow: /subscribe\nDisallow: /thanks/\n\n" for b in bots) + f"Sitemap: {BASE}/sitemap.xml\n"
    write("/robots.txt", robots)
    llms = f"""# Doctor Biscotti

> Doctor Biscotti is a small-batch biscotti brand from Vail, Colorado, launching in spring 2027. It makes three twice-baked flavors, each piece individually wrapped: Almond & Dark Chocolate, Vanilla Orange & Dark Chocolate (made without nuts) and Classic Vanilla (made without nuts). The brand is named for the founder's father, a physician. It is a cookie brand, not a medical product, and makes no health claims.

Key facts:
- Status: pre-launch. Not yet for sale. A free email waitlist, "the Doctor's List", is open at {BASE}/#list
- Planned launch: spring 2027, sold online
- Format: 8 individually wrapped biscotti per box
- Allergens: all flavors contain wheat and eggs. Almond & Dark Chocolate contains tree nuts (almonds). The two made-without-nuts flavors are baked in a kitchen that also handles almonds
- Contact: hello@doctorbiscotti.com

## Biscotti
""" + "".join(f"- [{f['rx']} {f['name']}]({BASE}/biscotti/{f['slug']}/): {f['short']}\n" for f in FLAVORS) + f"""
## About
- [Our story]({BASE}/our-story/): why the brand is called Doctor Biscotti
- [FAQ]({BASE}/faq/): launch timing, shipping, allergens, the name

## Guides
""" + "".join(f"- [{g['h1']}]({BASE}/guides/{g['slug']}/): {g['desc']}\n" for g in GUIDES)
    write("/llms.txt", llms)
    print(f"Built {len(urls)} indexable pages into {OUT}")


if __name__ == "__main__":
    main()
