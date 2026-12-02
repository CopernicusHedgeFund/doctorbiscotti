// Doctor Biscotti site worker (Cloudflare Pages advanced mode).
// Serves the static pages and handles the Doctor's List sign-up form at /subscribe.
// Sign-ups are saved in the KV namespace bound as DBLIST: key = email, value = {signed_up_utc, source}.
const back = (to) => new Response(null, { status: 303, headers: { Location: to } });

async function signup(request, env) {
  let form;
  try { form = await request.formData(); } catch { return back('/?signup=invalid#list'); }

  // Honeypot: real visitors never fill this in.
  if (String(form.get('website') || '').trim() !== '') return back('/thanks/');

  const email = String(form.get('email') || '').trim().toLowerCase();
  // Plain addresses only, starting with a letter or digit (blocks spreadsheet-formula values).
  const ok = email.length <= 254 && /^[a-z0-9][a-z0-9._%+\-]*@[a-z0-9](?:[a-z0-9\-]*[a-z0-9])?(?:\.[a-z0-9](?:[a-z0-9\-]*[a-z0-9])?)+$/.test(email);
  if (!ok) return back('/?signup=invalid#list');

  const source = String(form.get('source') || '').toLowerCase().replace(/[^a-z0-9\-]/g, '').slice(0, 60);

  if (!env.DBLIST) return new Response('Sorry, the list is unavailable right now. Please try again later.', { status: 500 });
  if ((await env.DBLIST.get(email)) === null) {
    const record = { signed_up_utc: new Date().toISOString().slice(0, 19).replace('T', ' '), source };
    await env.DBLIST.put(email, JSON.stringify(record), { metadata: record });
  }
  return back('/thanks/');
}

// ---- Visit counting (no cookies). One small KV record per page view, summed by /api/traffic. ----
const TZ = 'America/Denver';
const BOT = /bot|crawl|spider|slurp|preview|fetch|scan|monitor|curl|wget|python|httpclient|headless|lighthouse|facebookexternalhit|feed|archive|gpt|claude|anthropic|perplexity|bytespider|ccbot|semrush|ahrefs|dataprovider|go-http|java\/|okhttp|axios|node/i;
const dayOf = (d) => new Intl.DateTimeFormat('en-CA', { timeZone: TZ }).format(d);
const used = new Map(); // per-isolate daily write budget, so a flood can never use up the list's storage allowance
function budget(day, kind, max) {
  const k = day + kind;
  if (used.size > 8) used.clear();
  const n = (used.get(k) || 0) + 1;
  used.set(k, n);
  return n <= max;
}
function sourceOf(request, url) {
  const utm = (url.searchParams.get('utm_source') || '').toLowerCase().replace(/[^a-z0-9.\-]/g, '').slice(0, 30);
  if (utm) return utm;
  let h = '';
  try { h = new URL(request.headers.get('referer') || '').hostname.toLowerCase().replace(/^www\./, ''); } catch { return 'direct'; }
  if (!h) return 'direct';
  if (h === 'doctorbiscotti.com' || h.endsWith('.pages.dev')) return 'internal';
  if (/(^|\.)google\./.test(h)) return 'google';
  if (/(^|\.)bing\.com$/.test(h)) return 'bing';
  if (/duckduckgo\.com$/.test(h)) return 'duckduckgo';
  if (/yahoo\./.test(h)) return 'yahoo';
  if (/facebook\.com$|fb\.com$/.test(h)) return 'facebook';
  if (/instagram\.com$/.test(h)) return 'instagram';
  if (/tiktok\.com$/.test(h)) return 'tiktok';
  if (/chatgpt\.com$|openai\.com$|claude\.ai$|perplexity\.ai$|copilot\.microsoft\.com$|gemini\.google\.com$/.test(h)) return 'ai-assistant';
  return h.slice(0, 40);
}
async function countView(request, env, url) {
  try {
    if (!env.DBLIST) return;
    const ua = request.headers.get('user-agent') || '';
    const person = !BOT.test(ua) && /Mozilla/.test(ua) && !!request.headers.get('accept-language') && (request.headers.get('accept') || '').includes('text/html');
    const now = new Date();
    const day = dayOf(now);
    if (!budget(day, person ? 'p' : 'b', person ? 500 : 250)) return;
    const ip = request.headers.get('cf-connecting-ip') || '';
    const dig = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(day + '|' + ip + '|' + ua));
    const h = [...new Uint8Array(dig)].slice(0, 5).map((b) => b.toString(16).padStart(2, '0')).join('');
    const meta = { b: person ? 0 : 1, h, s: sourceOf(request, url), p: url.pathname.slice(0, 80) };
    const key = 'v:' + day + ':' + now.getTime().toString(36) + Math.random().toString(36).slice(2, 8);
    await env.DBLIST.put(key, '', { metadata: meta, expirationTtl: 60 * 86400 });
  } catch { /* counting must never break the site */ }
}

// ---- /api/traffic: totals for the twice-monthly report. Only our own GitHub workflow may read it. ----
const b64u = (s) => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0));
async function githubOK(token) {
  try {
    const [h, p, s] = token.split('.');
    const head = JSON.parse(new TextDecoder().decode(b64u(h)));
    const c = JSON.parse(new TextDecoder().decode(b64u(p)));
    if (head.alg !== 'RS256') return false;
    if (c.iss !== 'https://token.actions.githubusercontent.com' || c.aud !== 'doctorbiscotti-traffic') return false;
    if (c.repository !== 'CopernicusHedgeFund/doctorbiscotti' || c.ref !== 'refs/heads/main') return false;
    if (!(c.exp > Date.now() / 1000)) return false;
    const jwks = await (await fetch('https://token.actions.githubusercontent.com/.well-known/jwks')).json();
    const jwk = jwks.keys.find((k) => k.kid === head.kid);
    if (!jwk) return false;
    const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
    return await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, b64u(s), new TextEncoder().encode(h + '.' + p));
  } catch { return false; }
}
const inc = (o, k, n = 1) => { o[k] = (o[k] || 0) + n; };
async function traffic(request, env) {
  let t = '';
  try { t = String((await request.formData()).get('t') || ''); } catch { /* fall through */ }
  if (!t || !(await githubOK(t))) return new Response('Not found', { status: 404 });
  const days = {}, saved = {}, signups = {}, pages = {}, peoplePages = {};
  const today = dayOf(new Date());
  const cut = dayOf(new Date(Date.now() - 14 * 86400000));
  let cursor, total = 0;
  do {
    const r = await env.DBLIST.list({ cursor, limit: 1000 });
    for (const k of r.keys) {
      const m = k.metadata || {};
      if (k.name.startsWith('v:')) {
        const day = k.name.slice(2, 12);
        const d = days[day] || (days[day] = { views: 0, people_views: 0, v: new Set(), pv: new Set(), sources: {}, people_sources: {} });
        d.views++; d.v.add(m.h);
        const landing = m.s && m.s !== 'internal';
        if (landing) inc(d.sources, m.s);
        if (!m.b) { d.people_views++; d.pv.add(m.h); if (landing) inc(d.people_sources, m.s); }
        if (day >= cut) { inc(pages, m.p || '?'); if (!m.b) inc(peoplePages, m.p || '?'); }
      } else if (k.name.startsWith('s:')) {
        saved[k.name.slice(2)] = m;
      } else if (k.name.includes('@') && k.name !== 'launch-test@doctorbiscotti.com') {
        total++;
        const ts = m.signed_up_utc ? new Date(m.signed_up_utc.replace(' ', 'T') + 'Z') : null;
        if (ts && !isNaN(ts)) inc(signups, dayOf(ts));
      }
    }
    cursor = r.list_complete ? undefined : r.cursor;
  } while (cursor);
  const out = {};
  for (const [day, m] of Object.entries(saved)) out[day] = m;
  let writes = 0;
  for (const [day, d] of Object.entries(days)) {
    const row = { views: d.views, visitors: d.v.size, people_views: d.people_views, people_visitors: d.pv.size, sources: d.sources, people_sources: d.people_sources };
    out[day] = row;
    // keep a permanent one-line summary of each finished day (the per-view records expire after 60 days)
    if (day < today && !saved[day] && writes < 10) {
      const top = (o) => Object.fromEntries(Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, 8));
      try { await env.DBLIST.put('s:' + day, '', { metadata: { ...row, sources: top(d.sources), people_sources: top(d.people_sources) } }); writes++; } catch { /* next run */ }
    }
  }
  const all = new Set([...Object.keys(out), ...Object.keys(signups), today]);
  const daily = [...all].sort().map((date) => ({ date, views: 0, visitors: 0, people_views: 0, people_visitors: 0, sources: {}, people_sources: {}, ...(out[date] || {}), signups: signups[date] || 0 }));
  const top = (o) => Object.fromEntries(Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, 15));
  return new Response(JSON.stringify({ generated: new Date().toISOString(), timezone: TZ, site: 'doctorbiscotti.com', signups_total: total, daily, top_pages_14d: top(pages), people_top_pages_14d: top(peoplePages) }), { headers: { 'content-type': 'application/json', 'cache-control': 'no-store' } });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.hostname === 'www.doctorbiscotti.com') {
      url.hostname = 'doctorbiscotti.com';
      return Response.redirect(url.toString(), 301);
    }
    if (url.pathname === '/subscribe' || url.pathname === '/subscribe/') {
      return request.method === 'POST' ? signup(request, env) : back('/#list');
    }
    if (url.pathname === '/api/traffic') {
      return request.method === 'POST' ? traffic(request, env) : new Response('Not found', { status: 404 });
    }
    const res = await env.ASSETS.fetch(request);
    if (request.method === 'GET' && res.status === 200 && url.hostname === 'doctorbiscotti.com' && (res.headers.get('content-type') || '').includes('text/html')) {
      ctx.waitUntil(countView(request, env, url));
    }
    return res;
  },
};
