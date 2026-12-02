// Doctor's List sign-up handler (Cloudflare Pages Function).
// Saves each sign-up in the KV namespace bound as DBLIST: key = email, value = {signed_up_utc, source}.
const back = (to) => new Response(null, { status: 303, headers: { Location: to } });

export async function onRequestPost({ request, env }) {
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

// Anything that isn't a form post goes back to the sign-up box.
export const onRequest = () => back('/#list');
