// Offline support for T5cockpit_Simulator.
// The page and manifest are fetched fresh when online (so updates arrive) and
// served from the cache when offline. Imagery and the 3D library are served
// from the cache first, and anything fetched while flying is cached too.
const CACHE = 't5-imagery';

self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  const fresh = /(\/|index\.html|manifest\.json|sw\.js)$/.test(url.pathname);
  e.respondWith((async () => {
    const cache = await caches.open(CACHE);
    if (fresh) {
      try {
        const r = await fetch(req, { cache: 'no-cache' }); // always check for a newer version when online
        if (r.ok) cache.put(req, r.clone());
        return r;
      } catch (err) {
        const hit = await cache.match(req, { ignoreSearch: true }) || (url.pathname.endsWith('/') && await cache.match('index.html'));
        return hit || Response.error();
      }
    }
    const hit = await cache.match(req, { ignoreSearch: true });
    if (hit) return hit;
    const r = await fetch(req);
    if (r.ok && /\.(jpg|js|json|wav|mp3|bin|png|webmanifest)$/.test(url.pathname)) cache.put(req, r.clone());
    return r;
  })());
});
