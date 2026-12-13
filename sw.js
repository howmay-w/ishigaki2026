// 行程頁：網路優先（有網路就拿最新版，沒網路用上次存的）
// 地圖圖磚與函式庫：快取優先（看過的區域離線也能顯示）
const PAGE = 'ishigaki-page-v1';
const ASSET = 'ishigaki-asset-v1';
const CORE = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png',
  'https://unpkg.com/leaflet@1.9.4/dist/leaflet.css', 'https://unpkg.com/leaflet@1.9.4/dist/leaflet.js'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(PAGE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => ![PAGE, ASSET].includes(k)).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  if (url.hostname === 'api.open-meteo.com') return; // 天氣自己處理
  const isPage = e.request.mode === 'navigate' || url.origin === location.origin;
  if (isPage) {
    e.respondWith(fetch(e.request).then(r => {
      const copy = r.clone(); caches.open(PAGE).then(c => c.put(e.request, copy)); return r;
    }).catch(() => caches.match(e.request).then(r => r || caches.match('./index.html'))));
    return;
  }
  e.respondWith(caches.match(e.request).then(hit => hit || fetch(e.request).then(r => {
    if (r.ok || r.type === 'opaque') { const copy = r.clone(); caches.open(ASSET).then(c => c.put(e.request, copy)); }
    return r;
  })));
});
