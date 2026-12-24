# English lines only (Kokoro af_nova), keeps the clearest take; saves every 15 lines so it can be stopped and resumed
import sys,json
src=open('rec.py').read();i=src.index("Z=Kokoro('tts/kokoro-v1.1-zh.onnx'");sys.argv=['rec.py','new']
src=src[:i].replace("if not ALL:E.pop('n6',None)\n","").replace("for k,t in T.items():\n    if k in E:continue\n","n0=0\nfor k,t in T.items():\n    if k in E:continue\n    n0+=1\n    if n0%15==0:put();print(n0,k,flush=True)\n")
def put():open('data/voice.js','w').write('/* 英文單字與稱讚：女聲 */\nwindow.VOICE='+json.dumps(E,indent=0)+';\n')
assert 'put()' in src
exec(src)
put();print('english',len(E))
