# Taiwanese Mandarin front end: text -> pinyin syllables (surface tones) -> ZipVoice tokens
import re,jieba,logging
from pypinyin import lazy_pinyin,Style,load_phrases_dict,load_single_dict,pinyin
from pypinyin.contrib.tone_convert import to_initials,to_finals_tone3
jieba.setLogLevel(logging.ERROR)
# readings used in Taiwan (Ministry of Education), where they differ from the mainland ones or where pypinyin guesses wrong
W={'企鵝':'qi4 e2','液':'yi4','微':'wei2','危險':'wei2 xian3','期待':'qi2 dai4','休息':'xiu1 xi2','頭髮':'tou2 fa3','法國':'fa4 guo2','亞':'ya3','亞洲':'ya3 zhou1','肯亞':'ken3 ya3','和':'han4','熟':'shou2','攪':'jiao3','癢':'yang3',
 '石虎':'shi2 hu3','刺蝟':'ci4 wei4','樹懶':'shu4 lan3','水豚':'shui3 tun2','海鸚':'hai3 ying1','犰狳':'qiu2 yu2','白鸛':'bai2 guan4','鼴鼠':'yan3 shu3','鴯鶓':'er2 miao2','鴨嘴獸':'ya1 zui3 shou4','金龜子':'jin1 gui1 zi3','火鶴':'huo3 he4','丹頂鶴':'dan1 ding3 he4','狐獴':'hu2 meng3','小獴':'xiao3 meng3','馬島獴':'ma3 dao3 meng3','馬島蝟':'ma3 dao3 wei4','獾':'huan1','浣熊':'huan3 xiong2','河狸':'he2 li2','羊駝':'yang2 tuo2','駱駝':'luo4 tuo2','貴賓狗':'gui4 bin1 gou3','柯基犬':'ke1 ji1 quan3','柴犬':'chai2 quan3','耳廓狐':'er3 kuo4 hu2','戴勝鳥':'dai4 sheng4 niao3','長臂猿':'chang2 bi4 yuan2','無尾熊':'wu2 wei3 xiong2','雪猴':'xue3 hou2','藍鵲':'lan2 que4','穿山甲':'chuan1 shan1 jia3','彌猴':'mi2 hou2','獼猴':'mi2 hou2','變色龍':'bian4 se4 long2','虎鯨':'hu3 jing1','知更鳥':'zhi1 geng1 niao3','梅花鹿':'mei2 hua1 lu4','眼鏡蛇':'yan3 jing4 she2','天竺鼠':'tian1 zhu2 shu3','陸龜':'lu4 gui1','長頸鹿':'chang2 jing3 lu4','孟加拉虎':'meng4 jia1 la1 hu3','蝙蝠':'bian1 fu2','乳牛':'ru3 niu2','壁虎':'bi4 hu3','白鷺':'bai2 lu4','螃蟹':'pang2 xie4',
 '奇異果':'qi2 yi4 guo3','奇異鳥':'qi2 yi4 niao3','起司':'qi3 si1','焦糖':'jiao1 tang2','檸檬':'ning2 meng2','葡萄':'pu2 tao2','巧克力':'qiao3 ke4 li4','抹茶':'mo3 cha2','榛果':'zhen1 guo3','椰子':'ye2 zi5','夾':'jia2','夾心':'jia2 xin1','芝麻':'zhi1 ma2','霜淇淋':'shuang1 qi2 lin2','冰淇淋':'bing1 qi2 lin2','剉冰':'cuo4 bing1','剉冰冰':'cuo4 bing1 bing1','刨':'bao4','刨雪花':'bao4 xue3 hua1','車輪餅':'che1 lun2 bing3','麻糬':'ma2 shu3','鯛魚燒':'diao1 yu2 shao1','聖代':'sheng4 dai4','可頌':'ke3 song4','可麗餅':'ke3 li4 bing3','舒芙蕾':'shu1 fu2 lei3','塔可':'ta3 ke3','吉拿棒':'ji2 na2 bang4','千層酥':'qian1 ceng2 su1','蛋白霜':'dan4 bai2 shuang1','優格昔':'you1 ge2 xi2','優格':'you1 ge2','奶昔':'nai3 xi2','土鍋':'tu3 guo1','尖尖鍋':'jian1 jian1 guo1','糯米':'nuo4 mi3','薄荷':'bo4 he2','香草莢':'xiang1 cao3 jia2','香草籽':'xiang1 cao3 zi3','棉花糖':'mian2 hua1 tang2','肉桂捲':'rou4 gui4 juan3','果凍':'guo3 dong4','泡芙':'pao4 fu2','繃帶':'beng1 dai4','焦':'jiao1','餅乾':'bing3 gan1','奶酥':'nai3 su1','毛線':'mao2 xian4','堅果':'jian1 guo3','煉乳':'lian4 ru3','糊':'hu2','麵糊':'mian4 hu2','麵糰':'mian4 tuan2',
 '喜歡':'xi3 huan1','醫生':'yi1 sheng1','朋友':'peng2 you3','衣服':'yi1 fu2','漂亮':'piao4 liang4','舒服':'shu1 fu2','眼睛':'yan3 jing1','耳朵':'er3 duo1','尾巴':'wei3 ba1','月亮':'yue4 liang4','星星':'xing1 xing1','謝謝':'xie4 xie4','把拔':'ba3 ba2','馬麻':'ma3 ma2','寶寶':'bao3 bao3','泡泡':'pao4 pao4','亮晶晶':'liang4 jing1 jing1','毛茸茸':'mao2 rong2 rong2','軟綿綿':'ruan3 mian2 mian2','圓滾滾':'yuan2 gun3 gun3','暖呼呼':'nuan3 hu1 hu1','輕飄飄':'qing1 piao1 piao1','頭暈暈':'tou2 yun1 yun1','冰冰涼涼':'bing1 bing1 liang2 liang2','翻跟斗':'fan1 gen1 dou3','翹起來':'qiao4 qi3 lai2','勇敢':'yong3 gan3','一點點':'yi4 dian3 dian3','笛子':'di2 zi5','扇子':'shan4 zi5','驢子':'lu:2 zi5','兔子':'tu4 zi5','獅子':'shi1 zi5','杯子':'bei1 zi5','桶子':'tong3 zi5','盤子':'pan2 zi5','肚子':'du4 zi5','鼻子':'bi2 zi5','脖子':'bo2 zi5','棒子':'bang4 zi5','梳子':'shu1 zi5','鏟子':'chan3 zi5','裙子':'qun2 zi5','蓋子':'gai4 zi5','葉子':'ye4 zi5','旗子':'qi2 zi5','沙子':'sha1 zi5','橘子':'ju2 zi5',
 '結冰':'jie2 bing1','打結':'da3 jie2','轉圈圈':'zhuan4 quan1 quan1','轉一轉':'zhuan4 yi2 zhuan4','轉轉':'zhuan4 zhuan4','轉':'zhuan3','轉風扇':'zhuan4 feng1 shan4','滑梯':'hua2 ti1','溜':'liu1','溜滑梯':'liu1 hua2 ti1','溜冰':'liu1 bing1','著喝':'zhe5 he1','橫著':'heng2 zhe5','長高高':'zhang3 gao1 gao1','長出':'zhang3 chu1','長得':'zhang3 de5','變好長':'bian4 hao3 chang2','長腳':'chang2 jiao3','長臉':'chang2 lian3','好長好長':'hao3 chang2 hao3 chang2','拉長長':'la1 chang2 chang2','長長的':'chang2 chang2 de5','長長冰':'chang2 chang2 bing1','倒長長':'dao4 chang2 chang2','倒進':'dao4 jin4','倒下去':'dao4 xia4 qu4','倒水':'dao4 shui3','倒麵糊':'dao4 mian4 hu2','倒玉米':'dao4 yu4 mi3','倒出來':'dao4 chu1 lai2','倒茶':'dao4 cha2','掉':'diao4','沾':'zhan1','裹':'guo3','黏':'nian2','黏緊緊':'nian2 jin3 jin3','貼布':'tie1 bu4','貼上去':'tie1 shang4 qu4','敷':'fu1','冰敷':'bing1 fu1','量體溫':'liang2 ti3 wen1','擠':'ji3','搗':'dao3','擀':'gan3','剝':'bo1','刮':'gua1','啃':'ken3','榨':'zha4','搓':'cuo1','榨橘子汁':'zha4 ju2 zi5 zhi1','攪拌':'jiao3 ban4','一條':'yi4 tiao2','還':'hai2','都':'dou1','只':'zhi3','重':'chong2','樂園':'le4 yuan2','遊樂園':'you2 le4 yuan2','好漂亮':'hao3 piao4 liang4','盪':'dang4','盪來盪去':'dang4 lai2 dang4 qu4','濺':'jian4','掀':'xian1','掀開':'xian1 kai1','開屏':'kai1 ping2','隻':'zhi1','單腳':'dan1 jiao3','量':'liang2','秘魯':'bi4 lu3','埃及':'ai1 ji2','摩洛哥':'mo2 luo4 ge1','紐西蘭':'niu3 xi1 lan2','馬達加斯加':'ma3 da2 jia1 si1 jia1','澳洲':'ao4 zhou1','義大利':'yi4 da4 li4','巴西':'ba1 xi1','墨西哥':'mo4 xi1 ge1','土耳其':'tu3 er3 qi2','泰國':'tai4 guo2','木乃伊':'mu4 nai3 yi1','金字塔':'jin1 zi4 ta3','撲通':'pu1 tong1','噗通':'pu1 tong1','噗滋':'pu1 zi1','噗嚕':'pu1 lu1','咕嚕':'gu1 lu1','咕嘟':'gu1 du1','咕咚':'gu1 dong1','轟隆':'hong1 long1','喀噠':'ka1 da1','喀嚓':'ka1 ca1','咔滋':'ka1 zi1','噹啷':'dang1 lang1','咿喔':'yi1 wo1','滋滋滋':'zi1 zi1 zi1','嘶嘶嘶':'si1 si1 si1','啾啾啾':'jiu1 jiu1 jiu1','呱呱':'gua1 gua1','吱吱吱':'zi1 zi1 zi1','咚咚咚':'dong1 dong1 dong1','嗡嗡嗡':'weng1 weng1 weng1','哞':'mou1','咩':'mie1','汪汪':'wang1 wang1','汪':'wang1','吼':'hou3','吼吼':'hou3 hou3','啊嗚':'a1 wu1','咻':'xiu1','呀呼':'ya1 hu1','叮叮':'ding1 ding1','咦':'yi2','哇':'wa1','嗯':'en1','哎呀':'ai1 ya1','掰掰':'bai1 bai1','扭到':'niu3 dao4','香噴噴':'xiang1 pen1 pen1','骨頭':'gu3 tou2','石膏':'shi2 gao1','嘟嘟嘴':'du1 du1 zui3','噗':'pu1','砰砰砰':'peng1 peng1 peng1','呼呼呼':'hu1 hu1 hu1'}
PART={'喔':'o5','囉':'luo5','耶':'ye1','啦':'la5','吧':'ba5','呢':'ne5','嗎':'ma5','的':'de5','了':'le5','呀':'ya5','啊':'a5','們':'men5','著':'zhe5','得':'de5'}
KEEP=set('的了嗎吧呢啊喔囉啦耶呀們著得子')
D=sorted([k for k in W if len(k)>1],key=len,reverse=True)
def sylls(t):
    """list of (char, syllable+tone) and punctuation marks"""
    t=re.sub(r'[～~]','',t);out=[];i=0;segs=[]
    while i<len(t):
        for k in D:
            if t.startswith(k,i):segs.append((k,W[k].split()));i+=len(k);break
        else:
            j=i
            while j<len(t) and re.match(r'[\u4e00-\u9fff]',t[j]) and not any(t.startswith(k,j) for k in D):j+=1
            if j==i:segs.append((t[i],None));i+=1;continue
            for w in jieba.cut(t[i:j]):
                p=lazy_pinyin(w,style=Style.TONE3,neutral_tone_with_five=True,v_to_u=False);r=[]
                for n,(c,s) in enumerate(zip(w,p)):
                    if c in W:s=W[c]
                    elif c in PART and (n>0 or len(w)==1):s=PART[c]
                    elif s[-1]=='5' and c not in KEEP:s=lazy_pinyin(c,style=Style.TONE3,neutral_tone_with_five=True)[0]      # Taiwan keeps the full tone
                    r.append(s)
                segs.append((w,r))
            i=j
    if segs and segs[0][0]=='耶':segs[0]=('耶',['ye1'])
    return segs
def sandhi(segs):
    o=[]                                                        # flat list [char,syl,word index]
    for wi,(w,p) in enumerate(segs):
        if p is None:o.append([w,None,wi])
        else:o+=[[c,s,wi] for c,s in zip(w,p)]
    T=lambda k:o[k][1][-1] if 0<=k<len(o) and o[k][1] else ''
    for k,(c,s,wi) in enumerate(o):
        if c=='一' and s and s[:2]=='yi' and T(k+1) and not(k and o[k-1][0] in '第'):
            o[k][1]='yi2' if T(k+1)=='4' or (T(k+1)=='5') else 'yi4'
        if c=='不' and T(k+1)=='4':o[k][1]='bu2'
    k=0
    while k<len(o):                                             # third tones: 3 3 -> 2 3, runs of three depend on the words
        if T(k)=='3':
            j=k
            while T(j+1)=='3':j+=1
            n=j-k+1
            if n==2:o[k][1]=o[k][1][:-1]+'2'
            elif n>=3:
                for m in range(k,j):
                    if o[m][2]==o[m+1][2] or m==j-1 or (m+1<j and o[m+1][2]!=o[m+2][2]):o[m][1]=o[m][1][:-1]+'2'
            k=j
        k+=1
    return o
def g2p(t):return [(c,s) for c,s,_ in sandhi(sylls(t))]
def toks(s):
    s=s.replace('u:','v');a=to_initials(s,strict=False);b=to_finals_tone3(s,strict=False,neutral_tone_with_five=True);return ([a+'0'] if a else [])+([b] if b else [])
PU={'，':',','！':'!','。':'.','？':'?','、':',','：':',',',':',','!':'!','?':'?','.':'.'}
if __name__=='__main__':
    import sys
    for t in sys.argv[1:]:print(t,'→',' '.join(s or c for c,s in g2p(t)))
