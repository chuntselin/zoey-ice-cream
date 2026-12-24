# every Chinese line the game can say -> lines.json
import re,json
s=open('game/index.html').read();L=[]
add=lambda t:(t not in L) and L.append(t)
for x in re.findall(r"(?:want|yum):'([^']+)'",s):add(x)
nm=[x for x in re.findall(r"\{a:'\w+',\s*name:'([^']+)'",s)]
for n in nm:add(n+'！叮叮，搖鈴鐺！')
i=s.index("w={pour:");j=s.index("}[k]",i)
for x in re.findall(r"'([^']*[\u4e00-\u9fff][^']*)'",s[i:j]):add(x)
for x in re.findall(r"say:'([^']+)'",s):add(x)
for x in re.findall(r"say\('([^']*[\u4e00-\u9fff][^']*)'\)",s):add(x)
for k,n in dict(re.findall(r"(\w+):\{c:'#\w+',d:'#\w+',n:'([^']+)'\}",s)).items():
    if k not in('water','stickw','heartw','umb','flag') and not k.endswith('_w'):add(n+'的？咦！也好好吃！')
for m in re.finditer(r"say\(\[([^\]]+)\]",s):
    for x in re.findall(r"'([^']*[\u4e00-\u9fff][^']*)'",m[1]):add(x)
isl=re.findall(r"\{name:'([^']+島)'",s);nx=re.findall(r"next:'([^']+)'",s)+re.findall(r"const NEXT='([^']+)'",s)
for n in isl:add(n+'，完成！')
for n in nx:add('下一站，'+n+'！')
for n in('放氣球！','放熱氣球！','放星星！'):add('大家都來了！爸爸媽媽也來了！點一點，'+n)
L=[x for x in L if "'" not in x and '+' not in x];json.dump(L,open('lines.json','w'),ensure_ascii=False);print(len(L))
