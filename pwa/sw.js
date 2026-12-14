/* DartsLIP hors ligne — version synchronisée avec les autres paquets. */
var CACHE_NAME = 'dartslip-1.0.0';
var FILES = ['./','./index.html','./style.css','./manifest.webmanifest','./js/engine.js','./js/qr.js','./js/storage.js','./js/camera.js','./js/sync.js','./js/app.js','../assets/mark.svg','../assets/icon-192.png'];
self.addEventListener('install',function(e){e.waitUntil(caches.open(CACHE_NAME).then(function(c){return c.addAll(FILES);}));self.skipWaiting();});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(keys){return Promise.all(keys.map(function(k){if(k!==CACHE_NAME)return caches.delete(k);}));}));self.clients.claim();});
self.addEventListener('fetch',function(e){if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request).then(function(r){return r||fetch(e.request).then(function(n){var copy=n.clone();caches.open(CACHE_NAME).then(function(c){c.put(e.request,copy);});return n;});}).catch(function(){return caches.match('./index.html');}));});
