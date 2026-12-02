#!/usr/bin/env python3
"""Doctor Biscotti traffic report: email.html, chart PNGs, a PDF and manifest.json.

Usage: python3 tools/report_email.py traffic_live.json out_dir
Numbers are copied from the snapshot exactly; nothing is rounded or estimated.
Chart rules (Ward): a running-total line since launch with a daily-volume bar pane under it, same dates;
real people shown separately from the total that includes bots.
"""
import datetime as dt, html, json, os, sys
from zoneinfo import ZoneInfo
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

NAVY, RED, GREEN, CREAM, PAPER, INK = "#1F2A44", "#A23B2A", "#2F5D50", "#F4EFE6", "#EAE2D3", "#3D4660"
COUNT_START = "2026-12-01"  # visit counting was switched on the evening of Dec 1, 2026


def period(today):
    if today.day >= 15:
        return today.replace(day=1), today.replace(day=14)
    end = today.replace(day=1) - dt.timedelta(days=1)
    return end.replace(day=15), end


def fmt(d):
    return f"{d.strftime('%b')} {d.day}, {d.year}"


def pair(dates, a, b, la, lb, title, path, ca=NAVY, cb=RED):
    """Top: running totals. Bottom: daily volume. Same dates."""
    run = lambda xs: [sum(xs[: i + 1]) for i in range(len(xs))]
    x = list(range(len(dates)))
    fig, (t, v) = plt.subplots(2, 1, figsize=(8, 5.2), sharex=True, gridspec_kw={"height_ratios": [3, 1.6], "hspace": 0.08}, facecolor=CREAM)
    for ax in (t, v):
        ax.set_facecolor("#FBF7EF"); ax.grid(axis="y", color=PAPER, lw=1); ax.set_axisbelow(True)
        for s in ("top", "right"): ax.spines[s].set_visible(False)
        ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True, nbins=5))
    t.plot(x, run(a), color=ca, lw=2.4, marker="o", ms=3.5, label=f"{la} (running total: {sum(a):,})")
    t.plot(x, run(b), color=cb, lw=2.4, marker="o", ms=3.5, label=f"{lb} (running total: {sum(b):,})")
    t.set_title(title, color=NAVY, fontsize=13, loc="left", fontweight="bold")
    t.legend(frameon=False, fontsize=9, loc="upper left"); t.set_ylim(bottom=0)
    w = 0.4
    v.bar([i - w / 2 for i in x], a, w, color=ca, label=f"Daily {la.lower()}")
    v.bar([i + w / 2 for i in x], b, w, color=cb, label=f"Daily {lb.lower()}")
    v.set_ylabel("Daily volume", fontsize=8, color=INK); v.legend(frameon=False, fontsize=8, loc="upper left", ncol=2); v.set_ylim(0, max(a + b + [1]) * 1.4)
    step = max(1, len(dates) // 10)
    v.set_xticks(x[::step]); v.set_xticklabels([dt.date.fromisoformat(d).strftime("%b %-d") for d in dates[::step]], fontsize=8)
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor=CREAM); return fig


def bars(items, title, path, color=GREEN):
    items = items[:10][::-1]
    fig, ax = plt.subplots(figsize=(8, max(1.6, 0.42 * len(items) + 1)), facecolor=CREAM)
    ax.set_facecolor("#FBF7EF")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.barh([k for k, _ in items], [n for _, n in items], color=color)
    for i, (_, n) in enumerate(items): ax.text(n, i, f" {n:,}", va="center", fontsize=9, color=NAVY)
    ax.set_title(title, color=NAVY, fontsize=13, loc="left", fontweight="bold")
    ax.xaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True, nbins=5)); ax.tick_params(labelsize=9)
    fig.savefig(path, dpi=150, bbox_inches="tight", facecolor=CREAM); return fig


def main():
    src, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    d = json.load(open(src))
    today = dt.datetime.now(ZoneInfo("America/Denver")).date()
    if len(sys.argv) > 3: today = dt.date.fromisoformat(sys.argv[3])
    p0, p1 = period(today)
    by = {r["date"]: r for r in d["daily"]}
    first = max(min(by) if by else COUNT_START, COUNT_START)
    last = (today - dt.timedelta(days=1)).isoformat()
    if last < first: last = first
    dates, cur = [], dt.date.fromisoformat(first)
    while cur.isoformat() <= last:
        dates.append(cur.isoformat()); cur += dt.timedelta(days=1)
    zero = {"views": 0, "visitors": 0, "people_views": 0, "people_visitors": 0, "signups": 0, "sources": {}, "people_sources": {}}
    rows = [{**zero, **by.get(x, {})} for x in dates]
    col = lambda k: [r[k] for r in rows]
    inp = [r for x, r in zip(dates, rows) if p0.isoformat() <= x <= p1.isoformat()]
    P = lambda k: sum(r[k] for r in inp)
    T = lambda k: sum(r[k] for r in rows)
    srcs = {}
    for r in rows:
        for k, n in (r.get("people_sources") or {}).items(): srcs[k] = srcs.get(k, 0) + n
    srcs = sorted(srcs.items(), key=lambda kv: -kv[1])
    psrcs = {}
    for r in inp:
        for k, n in (r.get("people_sources") or {}).items(): psrcs[k] = psrcs.get(k, 0) + n
    google, bing = psrcs.get("google", 0), psrcs.get("bing", 0)
    pages = sorted((d.get("people_top_pages_14d") or {}).items(), key=lambda kv: -kv[1])
    signup_days = [r["signups"] for r in rows]
    listed_before = d["signups_total"] - sum(by.get(x, {}).get("signups", 0) for x in by if x >= first)

    imgs, figs = [], []
    def add(name, fig): imgs.append(name); figs.append(fig)
    add("total.png", pair(dates, col("views"), col("visitors"), "Page views", "Visitors", "Everything, bots included: total since launch", f"{out}/total.png"))
    add("people.png", pair(dates, col("people_views"), col("people_visitors"), "Real page views", "Real visitors", "Real people only (bots removed)", f"{out}/people.png", GREEN, RED))
    fig, (t, v) = plt.subplots(2, 1, figsize=(8, 4.6), sharex=True, gridspec_kw={"height_ratios": [3, 1.6], "hspace": 0.08}, facecolor=CREAM)
    x = list(range(len(dates))); run = [max(listed_before, 0) + sum(signup_days[: i + 1]) for i in x]
    for ax in (t, v):
        ax.set_facecolor("#FBF7EF"); ax.grid(axis="y", color=PAPER, lw=1); ax.set_axisbelow(True)
        for s in ("top", "right"): ax.spines[s].set_visible(False)
        ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True, nbins=5)); ax.set_ylim(bottom=0)
    t.plot(x, run, color=RED, lw=2.6, marker="o", ms=3.5); t.set_ylim(0, max(run + [1]) * 1.25 + 1)
    t.set_title(f"The Doctor's List: {d['signups_total']:,} signed up", color=NAVY, fontsize=13, loc="left", fontweight="bold")
    v.bar(x, signup_days, 0.6, color=RED); v.set_ylabel("Daily sign-ups", fontsize=8, color=INK); v.set_ylim(0, max(signup_days + [1]) * 1.25 + 0.5)
    step = max(1, len(dates) // 10); v.set_xticks(x[::step]); v.set_xticklabels([dt.date.fromisoformat(z).strftime("%b %-d") for z in dates[::step]], fontsize=8)
    fig.savefig(f"{out}/list.png", dpi=150, bbox_inches="tight", facecolor=CREAM); add("list.png", fig)
    if srcs: add("sources.png", bars(srcs, "Where real visitors came from (since launch)", f"{out}/sources.png"))
    if pages: add("pages.png", bars(pages, "Pages real people read most (last 14 days)", f"{out}/pages.png", NAVY))

    title = f"Doctor Biscotti report: {fmt(p0)} to {fmt(p1)}"
    cards = [("Real visitors", P("people_visitors")), ("Real page views", P("people_views")), ("New on the Doctor's List", P("signups")), ("Doctor's List, total", d["signups_total"])]
    lines = [
        f"Real people: {P('people_visitors'):,} visitors and {P('people_views'):,} page views this period ({T('people_visitors'):,} and {T('people_views'):,} since counting began).",
        f"Everything, bots included: {P('visitors'):,} visitors and {P('views'):,} page views this period ({T('visitors'):,} and {T('views'):,} since counting began).",
        f"From search this period: Google {google:,}, Bing {bing:,}.",
        f"The Doctor's List: {P('signups'):,} new sign-ups this period, {d['signups_total']:,} in total.",
    ]
    note = f"Visit counting began {fmt(dt.date.fromisoformat(COUNT_START))}. Visitors are counted per day, so one person on two days counts twice. Snapshot taken {d['generated'][:16].replace('T', ' ')} UTC."
    if not inp: lines.insert(0, "There are no counted days in this period yet, so the period figures are 0.")
    thanks = "Every one of these visits is someone meeting the original Doctor Biscotti. Thank you for building this for your dad."

    e = html.escape
    card_html = "".join(f'<td style="background:#FBF7EF;border:2px solid {NAVY};padding:14px 10px;text-align:center;width:25%"><div style="font:400 30px Georgia,serif;color:{RED}">{n:,}</div><div style="font:600 11px Arial;letter-spacing:.08em;text-transform:uppercase;color:{NAVY}">{e(l)}</div></td>' for l, n in cards)
    def table(items, h1):
        if not items: return ""
        r = "".join(f'<tr><td style="padding:5px 10px;border-bottom:1px solid {PAPER}">{e(k)}</td><td style="padding:5px 10px;border-bottom:1px solid {PAPER};text-align:right">{n:,}</td></tr>' for k, n in items[:12])
        return f'<table style="border-collapse:collapse;width:100%;font:14px Arial;color:{NAVY};margin:6px 0 18px"><tr><th style="text-align:left;padding:5px 10px;border-bottom:2px solid {NAVY}">{e(h1)}</th><th style="text-align:right;padding:5px 10px;border-bottom:2px solid {NAVY}">Count</th></tr>{r}</table>'
    img = lambda i: f'<img src="cid:att{i}" alt="" style="width:100%;max-width:640px;display:block;margin:14px 0">'
    body = f"""<div style="background:{CREAM};padding:20px"><div style="max-width:660px;margin:0 auto;background:{CREAM};font:16px/1.5 Arial;color:{NAVY}">
<div style="border:3px solid {NAVY};padding:6px"><div style="border:1px solid {NAVY};padding:22px;text-align:center">
<div style="font:600 13px 'Courier New',monospace;letter-spacing:.4em">DOCTOR</div><div style="font:400 44px Georgia,serif;color:{RED}">Biscotti</div>
<div style="font:600 12px 'Courier New',monospace;letter-spacing:.12em;margin-top:6px">TRAFFIC CHART · {e(fmt(p0).upper())} TO {e(fmt(p1).upper())}</div></div></div>
<p style="font-size:18px;margin:18px 0 10px">The doctor is in. Here is how doctorbiscotti.com did.</p>
<table style="border-collapse:separate;border-spacing:6px;width:100%"><tr>{card_html}</tr></table>
<ul style="padding-left:20px">{''.join(f'<li>{e(x)}</li>' for x in lines)}</ul>
{''.join(img(i) for i in range(min(3, len(imgs))))}
{img(imgs.index('sources.png')) if 'sources.png' in imgs else ''}{table(srcs, 'Where real visitors came from, since launch')}
{img(imgs.index('pages.png')) if 'pages.png' in imgs else ''}{table(pages, 'Page, real people, last 14 days')}
<div style="background:{NAVY};color:#FBF7EF;padding:18px;margin-top:10px">{e(thanks)}</div>
<p style="font-size:12px;color:{INK}">{e(note)} The PDF copy is attached.</p>
<p style="font-size:13px">Doctor Biscotti traffic report</p></div></div>"""
    open(f"{out}/email.html", "w").write(body)

    pdf = f"{out}/Doctor-Biscotti-traffic-{p1.isoformat()}.pdf"
    with PdfPages(pdf) as pp:
        f = plt.figure(figsize=(8.5, 11), facecolor=CREAM)
        f.text(0.5, 0.90, "D O C T O R", ha="center", fontsize=13, color=NAVY, family="monospace", fontweight="bold")
        f.text(0.5, 0.84, "Biscotti", ha="center", fontsize=46, color=RED, family="serif")
        f.text(0.5, 0.80, f"Traffic report · {fmt(p0)} to {fmt(p1)}", ha="center", fontsize=12, color=NAVY)
        f.add_artist(plt.Line2D([0.1, 0.9], [0.77, 0.77], color=NAVY, lw=2))
        for i, (l, n) in enumerate(cards):
            cx = 0.2 + i * 0.2
            f.text(cx, 0.70, f"{n:,}", ha="center", fontsize=28, color=RED, family="serif")
            f.text(cx, 0.675, l.upper(), ha="center", fontsize=7, color=NAVY, fontweight="bold")
        y = 0.60
        import textwrap
        for ln in lines + ["", thanks, "", note]:
            for part in (textwrap.wrap(ln, 92) or [""]):
                f.text(0.1, y, part, fontsize=10.5, color=NAVY); y -= 0.022
            y -= 0.008
        pp.savefig(f, facecolor=CREAM)
        for g in figs:
            pp.savefig(g, facecolor=CREAM, bbox_inches="tight")
    text = title + "\n\n" + "\n".join("- " + x for x in lines) + "\n\n" + thanks + "\n\n" + note
    json.dump({"subject": title, "text": text, "images": imgs, "pdf": os.path.basename(pdf)}, open(f"{out}/manifest.json", "w"), indent=1)
    print(title); print(text)


if __name__ == "__main__":
    main()
