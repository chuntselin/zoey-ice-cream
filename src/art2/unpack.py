# the game's pictures as files, and a copy of the page that tests can talk to
import re,base64,io,os
from PIL import Image
for f in('art','gown','doc'):
    s=open(f'/tmp/art/game/{f}.js').read()
    for i,m in enumerate(re.finditer(r'([A-Za-z0-9_]+)["\']?\s*[:=]\s*["\']data:image/(\w+);base64,([^"\']+)["\']',s)):Image.open(io.BytesIO(base64.b64decode(m[3]))).save(f'/tmp/art/src/{f}_{i}_{m[1]}.png')
s=open('/tmp/art/game/index.html').read();k="const hot=window.claude";assert s.count(k)>=1;open('/tmp/art/game/t.html','w').write(s.replace(k,"window.__ev=q=>eval(q);\n"+k,1))
