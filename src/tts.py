import json,base64,subprocess,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('tts/kokoro-v1.0.int8.onnx','tts/voices-v1.0.bin')
T=dict(honey="Honey!",milk="Milk!",berry="Strawberry!",mango="Mango!",blue="Blueberry!",sesame="Sesame!",choco="Chocolate!",matcha="Green tea!",sugar="Sugar!",rainbow="Sprinkles!",batter="Batter!",
 freeze="Freeze!",brr="So cold!",pull="Pull!",shave="Round and round!",slide="Side to side!",swirl="Swirl, swirl!",flip="Flip!",press="Push down!",dip="Dip!",feed="Here you go!",yum="Yummy!",achoo="Achoo!",
 bear="Bear!",cat="Leopard cat!",deer="Deer!",bird="Blue bird!",pang="Pangolin!",go="Let's go!",make="Make ice cream!",lantern="Lantern!",bell="Ding dong!",
 candy="Candy rain!",firework="Fireworks!",butterfly="Butterflies!",dolphin="Dolphin!",leaf="Bamboo!",light="Lights on!",good="Good job!",
 p1="Good job!",p2="Great!",p3="Awesome!",p4="Well done!",p5="You did it!",p6="Wow!",p7="Amazing!",p8="Super!",p9="Fantastic!",p10="Beautiful!",p11="Perfect!",p12="Hooray!",p13="I love it!",p14="So pretty!",p15="Nice work!",p16="Excellent!",
 c1="Great job, Zoey!",c2="You did it, Zoey!",c3="Zoey, you're a star!",c4="Amazing, Zoey! I'm so proud of you!",c5="Hooray for Zoey!",c6="Wonderful! Let's go to the next one!",
 nut="Hazelnut!",pist="Pistachio!",lemon="Lemon!",churn="Stir, stir, stir!",slice="Slice!",squeeze="Squeeze!",scrape="Scratch, scratch!",roll="Roll, roll!",cream="Whipped cream!",wafer="Cookie!",
 hog="Hedgehog!",wolf="Wolf!",fox="Fox!",hare="Rabbit!",boar="Wild boar!",ciao="Ciao! Hello, Italy!",birds="Birds!",splash="Splash!",flower="Sunflowers!",lemons="Lemon rain!",volcano="Volcano!",balloon="Balloon!",
 n1="One!",n2="Two!",n3="Three!",n4="Four!",n5="Five!",n6="Six!",n7="Seven!",n8="Eight!",n9="Nine!",n10="Ten!")
A={};D={}
for n,t in T.items():
    a,sr=k.create(t,voice='af_heart',speed=.88,lang='en-us');i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-600):i[-1]+2400];a=a/np.abs(a).max()*.9;D[n]=round(len(a)/sr,2)
    sf.write('t.wav',a,sr);subprocess.run('ffmpeg -y -loglevel error -i t.wav -ac 1 -b:a 48k t.mp3',shell=True,check=True);A[n]='data:audio/mpeg;base64,'+base64.b64encode(open('t.mp3','rb').read()).decode()
open('game/voice.js','w').write('/* 英文單字女聲（離線合成） */\nwindow.VOICE='+json.dumps(A,indent=0)+';\n');print(D)
