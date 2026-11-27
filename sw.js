// Généré par build.py, ne pas modifier à la main.
const CACHE = "edimbourg-ba3ebaeb19";
const FILES = ["./", "index.html", "manifest.webmanifest", "icone-180.png", "icone-192.png", "icone-512.png"];
self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
// La copie du téléphone s'affiche tout de suite, même avec un réseau faible.
// En arrière-plan, on récupère la dernière version : elle s'affichera à l'ouverture suivante.
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  const reseau = fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
    return r;
  });
  e.waitUntil(reseau.catch(() => {}));
  e.respondWith(caches.match(e.request, {ignoreSearch: true})
    .then(r => r || reseau.catch(() => caches.match("index.html"))));
});
