// Offline copy of the app: pages and the teacher's lists are fetched fresh when online, the cached copy is used offline.
const V = 'htt-2d5c0002';
const CORE = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'icons/apple-touch-icon.png', 'libs/html2canvas.min.js', 'libs/jspdf.umd.min.js'];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  const same = u.origin === location.origin, font = /fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if (!same && !font) return;
  // the big dictionary and fonts rarely change: cache first; everything else: network first
  const cacheFirst = font || u.pathname.endsWith('/data/dict.json');
  e.respondWith((async () => {
    const c = await caches.open(V);
    if (cacheFirst) { const hit = await c.match(e.request); if (hit) return hit; }
    try { const r = await fetch(e.request); if (r.ok || r.type === 'opaque') c.put(e.request, r.clone()); return r; }
    catch { const hit = await c.match(e.request, {ignoreSearch: true}); if (hit) return hit; throw new Error('offline'); }
  })());
});
