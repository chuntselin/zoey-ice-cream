import os,sys
_v=sys.argv;sys.argv=['x']
exec(open('asrc.py').read().split("V=json")[0])
import re
from pypinyin import lazy_pinyin as lp
from difflib import SequenceMatcher as SM
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.argv=_v
def hear(a,sr):return asr(a,sr)
def score(t,h):return SM(None,lp(re.sub(r'\W','',cc.convert(t))),lp(re.sub(r'\W','',h))).ratio()
