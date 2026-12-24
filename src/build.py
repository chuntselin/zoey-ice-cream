# base.html + scenes.js + isl/*.js -> game/index.html ; also checks syntax
import re,glob,subprocess,sys,json
s=open('base.html').read();L=sorted(glob.glob('isl/*.js'));nx,art="'日本'",'japan'
packs='\n'.join(open(f).read() for f in L);m=re.findall(r"//@next (\S+) (\S+)",packs)
if m:nx,art="'"+m[-1][0]+"'",m[-1][1]
s=s.replace('/*@ISLANDS@*/',packs+open('princess.js').read()+open('wear.js').read()).replace('/*@SCENES@*/',open('scenes.js').read()+open('map.js').read()+open('clinic.js').read()+open('castle.js').read()+open('code.js').read()).replace('/*@NEXT@*/',f"const NEXT={nx},NEXTART={art};")
s=s.replace('/*@VER@*/0',open('VERSION').read().strip())
s=re.sub(r"共[一二三四五六七八九十]+種動物",f"共{len(re.findall(r"\{a:'\w+',\s*name:",s))}種動物",s)
open('game/index.html','w').write(s);open('chk.js','w').write(re.findall(r'<script>(.*?)</script>',s,re.S)[0])
r=subprocess.run(['node','--check','chk.js'],capture_output=True,text=True);print('syntax','ok' if r.returncode==0 else r.stderr[:900]);r.returncode==0 and subprocess.run(['python3','split.py']);sys.exit(r.returncode)
