# docs/v*.js -> data/voice.js + data/voice-zh.js (the recordings are only stored once in the repository, inside the site)
import json,glob,os,sys
d=sys.argv[1] if len(sys.argv)>1 else '../docs';E={};V={};os.makedirs('data',exist_ok=True)
for f in sorted(glob.glob(d+'/v[0-9][0-9].js')):
    s=open(f).read().strip();assert s.startswith('VADD(');a,i=json.JSONDecoder().raw_decode(s,5);b,j=json.JSONDecoder().raw_decode(s,i+1);E.update(a);V.update(b)
open('data/voice.js','w').write('/* 英文單字與稱讚：女聲 */\nwindow.VOICE='+json.dumps(E,indent=0)+';\n')
open('data/voice-zh.js','w').write('/* 中文旁白：台灣國語女聲 */\nwindow.VZH='+json.dumps(V,indent=0,ensure_ascii=False)+';\n');print('recordings: English',len(E),'Chinese',len(V))
