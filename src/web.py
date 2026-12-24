# game/ -> docs/ : the stand-alone site for GitHub Pages (home-screen app, works offline, only changed files are downloaded after an update). usage: web.py [out]
import re,os,sys,json,hashlib,shutil
out=sys.argv[1] if len(sys.argv)>1 else 'docs';ver=open('VERSION').read().strip();os.makedirs(out,exist_ok=True)
for f in os.listdir(out):
    if f!='.nojekyll':os.remove(os.path.join(out,f))
h=lambda b:hashlib.sha256(b).hexdigest()[:10];J=sorted(f for f in os.listdir('game') if f.endswith('.js'));HV={}
for f in J:b=open('game/'+f,'rb').read();HV[f]=h(b);open(f'{out}/{f}','wb').write(b)
s=open('game/index.html').read()
# the content hash makes Safari fetch a new picture instead of its cached one
ICON=lambda n:f'icon-{n}.png?'+h(open(f'web/icon-{n}.png','rb').read())
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s,count=1)
r('user-scalable=no">','user-scalable=no,viewport-fit=cover">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">\n<meta name="apple-mobile-web-app-title" content="小羽冰淇淋">\n<meta name="robots" content="noindex,nofollow">\n<link rel="apple-touch-icon" href="'+ICON(180)+'">\n<link rel="icon" type="image/png" href="'+ICON(192)+'">\n<link rel="manifest" href="manifest.webmanifest">')
# iPadOS 26: the status bar lies over the page and blurs it, and an icon added with black-translucent also gets a page that is one status bar too short. So the picture starts below the status bar,
# and .rim gives WebKit the colour for the bar: a fixed, full-width, opaque element at the top edge replaces the blur (hit test 4 px below the top centre, more than 10 px high; WebKit LocalFrameView::fixedContainerEdges)
r('canvas{position:fixed;inset:0;width:100%;height:100%;','canvas{position:fixed;top:env(safe-area-inset-top);left:0;width:100%;height:calc(100% - env(safe-area-inset-top));')
r('</style>\n</head>','''.rim{position:fixed;top:0;left:0;right:0;background-color:#b6aac8;pointer-events:none}
#lid{height:env(safe-area-inset-top)}
#edge{height:12px;z-index:2147483647;-webkit-background-clip:text;background-clip:text}
@media (display-mode:standalone),(display-mode:fullscreen){html,body{height:100vh}}
</style>\n</head>''')
r('<div id="grain"','<div id="lid" class="rim" aria-hidden="true"></div>\n<div id="edge" class="rim" aria-hidden="true"></div>\n<div id="grain"')
r('<script src="art.js"></script>','<script>window.HV='+json.dumps(HV,separators=(',',':'))+'</script>\n<script src="art.js?'+HV['art.js']+'"></script>')
r('</body>',"<script>if('serviceWorker'in navigator&&location.protocol==='https:'||location.hostname==='localhost')navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(r=>{const f=()=>window.__vall?r.active&&r.active.postMessage('fill'):setTimeout(f,3000);f()}).catch(()=>{})</script>\n</body>")
open(out+'/index.html','w').write(s)
for f in os.listdir('web'):shutil.copy('web/'+f,out)
# no start_url: the icon then opens the page it was added from, transfer link included
open(out+'/manifest.webmanifest','w').write(json.dumps(dict(id='./',scope='./',name='小羽的冰淇淋車',short_name='小羽冰淇淋',lang='zh-Hant',display='fullscreen',display_override=['fullscreen','standalone'],orientation='any',background_color='#ffd9b0',theme_color='#ffd9b0',icons=[dict(src=ICON(n),sizes=f'{n}x{n}',type='image/png') for n in(192,512)]),ensure_ascii=False,indent=1))
open(out+'/sw.js','w').write('''// version '''+ver+'''. the page is always asked from the network first (4 s), everything else is kept by content fingerprint
const C='zoey-site',F='''+json.dumps(HV,separators=(',',':'))+''',CORE=['art.js','gown.js','doc.js','v00.js','v21.js'];
const root=self.registration.scope,U=f=>root+f+'?'+F[f];
self.addEventListener('install',e=>e.waitUntil((async()=>{const c=await caches.open(C);const add=async u=>{if(!await c.match(u)){const r=await fetch(u);if(r.ok)await c.put(u,r)}};try{const r=await fetch(root,{cache:'no-cache'});if(r.ok)await c.put(root,r)}catch(x){}for(const f of CORE)try{await add(U(f))}catch(x){}self.skipWaiting()})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('zoey-')&&k!==C)await caches.delete(k);const c=await caches.open(C),keep=new Set(Object.keys(F).map(U));for(const q of await c.keys()){const u=q.url;if(u.startsWith(root)&&/\\.js\\?/.test(u)&&!keep.has(u))await c.delete(q)}await self.clients.claim()})()));
self.addEventListener('message',e=>{if(e.data==='fill')e.waitUntil((async()=>{const c=await caches.open(C);for(const f in F)try{if(!await c.match(U(f))){const r=await fetch(U(f));if(r.ok)await c.put(U(f),r)}}catch(x){}})())});
const put=async(k,r)=>{if(r&&(r.ok||r.type==='opaque'))await(await caches.open(C)).put(k,r.clone());return r};
self.addEventListener('fetch',e=>{const q=e.request;if(q.method!=='GET')return;const u=new URL(q.url);
 if(q.url.startsWith(root)){const f=u.pathname.slice(new URL(root).pathname.length);
  if(q.mode==='navigate'||f===''||f==='index.html'){e.respondWith((async()=>{const net=fetch(root,{cache:'no-cache'}).then(r=>put(root,r));net.catch(()=>{});const slow=new Promise(r=>setTimeout(r,4000));let r;try{r=await Promise.race([net,slow])}catch(x){}if(r&&r.ok)return r;return await caches.match(root)||net})());return}
  if(/\\.js$/.test(f)&&u.search){e.respondWith(caches.match(q.url).then(r=>r||fetch(q.url).then(r=>put(q.url,r))));return}
  e.respondWith(fetch(q).then(r=>put(q,r)).catch(()=>caches.match(q)));return}
 if(/^fonts\\.(googleapis|gstatic)\\.com$/.test(u.hostname))e.respondWith(caches.match(q).then(r=>r||fetch(q).then(r=>put(q,r))))});
''')
open(out+'/.nojekyll','w').close();print('site',ver,len(os.listdir(out)),'files',round(sum(os.path.getsize(os.path.join(out,f)) for f in os.listdir(out))/1e6,1),'MB')
