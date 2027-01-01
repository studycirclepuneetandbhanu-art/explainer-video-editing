Y0,H=322,1274
LAST=75.35
TITLE=('No Real Roots','का सीन क्या है? 🤨');MUSIC=(104,2)
FRONT=[(0,12.9),(70.3,999)]
C={0:"कैसे हो बच्चा लोग? 👋",1:"होगे बढ़िया, हम भी बढ़िया,|*question* भी लाया हूँ बढ़िया 😎",2:"*99%* बच्चे",3:"*गलती* करेंगे इस question को ❌|फटाफट देखते हैं question कहता क्या है 👀",4:"उसने बोला है if *no roots* of the equation",5:"is *real*",6:"then",7:"*p* की value क्या होगी 🤔",
8:"अब उसने बोला है कि भाई इस|*quadratic equation* के roots",9:"*no real* नहीं हैं",10:"तो आपको *condition* पता है|for *no real roots*",11:"*D* जो होता है, वो होता है *less than zero*",12:"यानी *b² − 4ac* की value|*less than 0* हो",
13:"अगर मैं *b* देखूँ, तो जो कि यहाँ से है|मेरे पास *−p*, का whole square *minus 4*",14:"*a* की value है यहाँ पे *1*,|और *c* की value है मेरे पास *1*",15:"*less than zero*",16:"तो ये हो जाएगा *p² − 4* less than *0*",17:"*−4* उधर चला जाएगा,|तो *p² less than 4* हो जाएगा",18:"इसका क्या मतलब हो गया?|कि यानी जो *p* की value है",
19:"वो *−2* से तो *बड़ी* हो जाएगी ⬆️",20:"but *2* से *छोटी* हो जाएगी ⬇️",21:"तो *p* की value इस *range* में lie करेगी",22:"इसलिए मेरा इस question का जो answer होगा",23:"वो हो जाएगा *option number D* ✅",24:"ऐसे *important* और *hot questions* के लिए|channel को ज़रूर *follow* करिए 🔔",25:"*All the best!* ✨"}
C[9]="*real* नहीं हैं ❌"
SHOTS=[(0,1,1.03,0,800,0),(4,1.05,1.08,0,800,0),(7.7,1,1.07,0,800,0),(13.1,1,1.0,0,600,.4),(25.2,1.0,1.05,0,750,.5),(37.2,1.05,1.1,0,950,.5),(48,1.07,1.13,0,1100,.5),(58.5,1.1,1.16,0,1250,.5),(65.8,1,1.02,0,700,.5),(70.5,1,1.05,0,800,.3)]
SHOTS45=[(0,1,1.03,0,0,0),(4,1.04,1.07,0,0,0),(7.7,1,1.05,0,0,0),(13.1,1,1.0,0,0,.4),(25.2,1,1.03,0,0,.5),(37.2,1.03,1.05,0,880,.6),(48,1.05,1.08,0,980,.6),(58.5,1.06,1.1,0,1200,.6),(65.7,1,1.02,0,0,.5),(70.5,1,1.05,0,0,.3)]
def gfx(k):
    from kit import el,hl,r,fr,st,hook,eq,card,note,final,burst,step,whoosh,follow,sf,G,Y
    p='<i>p</i>';p2='<i>p</i><sup>2</sup>'
    step(0,0,'🎓 Class 10 • Quadratic Equations • MCQ');step(13.1,0,'❓ <b>QUESTION</b> — ध्यान से पढ़ो');step(25.3,1,'Condition लिखो: D &lt; 0');step(37.3,2,'Values put करो');step(48,3,'Solve करो');step(55.5,4,'p की range निकालो');step(68.7,99,'✅ <b>ANSWER: (D) −2 &lt; p &lt; 2</b>')
    st('👋 बच्चा लोग, कैसे हो?',2.2,4,x=420,rot=-5);st('हम भी बढ़िया 😎',4.2,7.0,c='w',rot=3);hook('<em>99%</em>','बच्चे यहाँ गलती करेंगे ❌',7.75,11.0);st('फटाफट देखते हैं 👀',11.1,13,c='w',rot=2)
    hl((44,332,270,386),14.5,25);hl((578,332,896,390),15.2,25,G);card(f'<i>x</i><sup>2</sup> − {p}<i>x</i> + 1 = 0<p>No real roots → {p} = <em>?</em></p>',16.3,25.1)
    card('<label>CONDITION</label>No real roots → '+r(31.6,'<em>D &lt; 0</em>','ding'),26.5,33);eq('b<sup>2</sup> − 4ac <em>&lt; 0</em>',33.1,37.2,'whoosh','drop')
    card('<div class=row><s>a = <em>1</em></s><s>b = <em>−p</em></s><s>c = <em>1</em></s></div>',38.2,47.9,y=1350)
    eq(r(39.9,f'(−{p})<sup>2</sup>')+r(41.8,' − 4')+r(43.4,'(<em>1</em>)')+r(45.3,'(<em>1</em>)')+r(46.7,' &lt; 0'),37.3,47.9,'whoosh')
    eq(f'{p2} − 4 &lt; 0',48.1,52.3,'whoosh');eq(f'{p2} &lt; <em>4</em>',52.4,58.4,'ding')
    NL='<svg style="position:static" width=640 height=130 viewBox="0 0 640 130"><line x1=20 y1=50 x2=620 y2=50 stroke=#fff stroke-width=6 /><line x1=180 y1=50 x2=460 y2=50 stroke=#00E0A4 stroke-width=16 /><circle cx=180 cy=50 r=15 fill=#0a0d14 stroke=#FFD60A stroke-width=7 /><circle cx=460 cy=50 r=15 fill=#0a0d14 stroke=#FFD60A stroke-width=7 /><text x=180 y=112 fill=#fff font-size=42 font-weight=800 text-anchor=middle>−2</text><text x=460 y=112 fill=#fff font-size=42 font-weight=800 text-anchor=middle>2</text><text x=320 y=112 fill=#FFD60A font-size=42 font-weight=800 text-anchor=middle>p</text></svg>'
    eq(r(58.6,f'−2 &lt; <em>{p}</em>')+r(61.2,' &lt; 2'),58.5,68.6,'whoosh');el('card',NL,540,LOWc,59.6,65.6 if k.F45 else 68.5,'rise',s='whoosh');hl((268,1168,622,1272),63.5,65.6,G,s='ding')
    final(f'(D) <em>−2 &lt; {p} &lt; 2</em>',68.75,70.5,label='CORRECT OPTION',y=780);hl((496,524,1042,604),68.9,70.5,G,s=None)
    st('अपना time आ गया! 😎🔥',70.6,72.2,y=1130);whoosh(4,7.7,13);follow(72.3,74.2,'✨ <b>All the best</b> Class 10! 🎯',74.8)
LOWc=1330
