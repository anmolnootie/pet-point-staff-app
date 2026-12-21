/* Opens instantly from the saved copy and fetches the newest copy in the background.
   The "new version" bar (version.json is never cached) tells the person when to tap Update. */
const C = 'pp-shell';
self.addEventListener('install', e => { self.skipWaiting(); });
self.addEventListener('activate', e => { e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return; /* server calls are never cached */
  if (/version\.json$/.test(u.pathname)) return; /* always live */
  e.respondWith(caches.match(r).then(m => {
    const net = fetch(r, { cache: 'no-cache' }).then(res => { if (res.ok) { const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; });
    return m ? (net.catch(() => {}), m) : net.catch(() => caches.match('index.html') || caches.match('./'));
  }));
});
