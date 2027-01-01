Y0,H=334,1274
LAST=98.3
TITLE=('LCM = HCF?','दिमाग हिला देगा 🤯');MUSIC=(96,2)
FRONT=[(0,19.3),(93.8,999)]
C={0:"Hello *Class 10* 👋",1:"*नया साल*, नए questions, नया जोश,|नए नंबर, नई उम्मीद ⚡",2:"आपके लिए *Chapter 1* का एक बहुत important|*MCQ* लेकर आया हूँ, जो कि *easy* भी है|और *tricky* भी है, और *99%* बच्चे|इस पर *गलत tick* लगा देंगे ❌",
3:"तो चलिए देखते हैं question है क्या 👀",4:"*LCM*",5:"and *HCF* of two *rational numbers*|are *equal*,",6:"then the numbers must be 🤔",7:"उसने कहा है कि 2 rational numbers|का जो *LCM* है",8:"वो *HCF* के ही *बराबर* है,|तो मैं assume कर लेता हूँ कि वो *k* है",
9:"अब हमने *formula* पढ़ा हुआ है|कि *LCM* into *HCF*",10:"हमेशा *product of numbers*|के बराबर होता है",11:"क्योंकि ये *k* into *k* है,",12:"तो ये हो जाएगा ऐसे",13:"तो *k²* is equal to *ab*. अब इसका क्या मतलब है|कि *a* भी एक factor है *k* का|और *b* भी उसका factor है",
14:"यानी *a* जो number हो जाएगा,|वो हो जाएगा *kx*",15:"और जो *b* number हो जाएगा,|वो हो जाएगा *ky*",16:"और *x* और *y* आपस में *co-prime* हैं",17:"अब अगर हम ये value वापस से यहाँ पर|*substitute* करें *a* और *b* की",18:"तो ये हो जाएगा *k²* is equal to",19:"*k²xy*",
20:"*k²* से *k²* cancel out हो जाएगा ✂️|यानी *xy* is equal to *1* आ जाएगा",21:"अब इस statement से ये imply होता है|कि *x* is equal to *y* is equal to *1*",22:"यानी",23:"अगर इन numbers का *co-prime* *1* है",24:"और ये condition फिर तभी *satisfy* करेगी",25:"जब *a* is equal to आपका भी आएगा",26:"*b* ✅",
27:"Question का जो answer होगा, वो दोनों|rational numbers *equal* हो जाएँगे 🎯",28:"ऐसे *important questions* के लिए आप हमारा|channel ज़रूर *follow* करिए 🔔|*All the best!* ✨"}
SHOTS=[(0,1,1.03,0,800,0),(4,1.05,1.08,0,800,0),(8.9,1,1.05,0,800,0),(14,1.07,1.1,0,800,0),(17.6,1,1.03,0,800,0),(19.7,1,1.0,0,600,.4),(33,1.0,1.06,0,850,.5),(51,1.0,1.02,0,950,.5),(62.4,1.06,1.12,0,1200,0),(75.2,1.1,1.16,0,1350,.5),(89.4,1,1.03,0,700,.5),(94,1,1.05,0,800,.3)]
def gfx(k):
    from kit import el,hl,r,fr,st,hook,eq,card,note,final,burst,step,whoosh,follow,sf,G,Y
    K2='k<sup>2</sup>'
    step(0,0,'🎓 Class 10 • Real Numbers • MCQ');step(19.7,0,'❓ <b>QUESTION</b> — ध्यान से पढ़ो');step(28.9,1,'मान लो LCM = HCF = k');step(33.1,2,'LCM × HCF वाला formula');step(51,3,'a और b को k में लिखो');step(62.5,4,'Substitute और solve');step(91.3,99,'✅ <b>ANSWER: (D) equal</b>')
    st('👋 Class 10 वालो!',2.38,4.0,x=350,rot=-5);st('नए नंबर, नई उम्मीद ⚡',5,8.8,c='w',rot=3);hook('<em>99%</em>','बच्चे यहाँ गलत tick लगाते हैं ❌',13.0,17.5);st('Option A, B, C या D? 🤔',17.7,19.8,c='w',rot=2)
    hl((120,344,232,394),19.8,25.9);hl((314,344,412,394),21.1,25.9,G);hl((28,392,168,440),23.3,25.9,'#ff5d8f')
    card('LCM = HCF<p>तो दोनों numbers <em>?</em></p>',23.4,28.8)
    card('LCM = HCF = <em><i>k</i></em>',29,33)
    eq('LCM × HCF = '+r(37.3,'<em>a × b</em>'),33.2,39.8,'whoosh','drop');eq('<i>k</i> × <i>k</i> = a × b',39.9,43.9);eq(f'{K2} = <em>ab</em>',44,51.1,'ding')
    eq('a = <em>kx</em>'+r(55.6,'<u></u>b = <em>ky</em>'),51.2,57.4,'whoosh');eq('x , y = <em>co-prime</em>',57.5,62.4,'ding')
    note('<b class=cr>✏️ Board correction</b>b = <em>ky</em> पढ़ें (board पर “by” लिखा है)',55.7,62.4,y=1180);hl((388,980,592,1050),55.8,62.4,'#ff5d8f',s='ding')
    eq(f'{K2} = ({K2})(xy)',62.6,70.6,'whoosh');eq(f'<k>{K2}</k> = <k>{K2}</k> xy',70.7,73.1,None);sf(71.6,'swish');eq('xy = <em>1</em>',73.2,77,'ding')
    eq('x = y = <em>1</em>',77.1,85.5,'ding');eq('a = '+r(88.2,'<em>b</em>'),85.6,91.2,'whoosh')
    final('(D) <em>equal</em>',91.3,93.9,label='CORRECT OPTION',y=760);hl((546,536,1044,606),91.4,93.9,G,s=None);st('99% वालों से आगे! 😎🔥',92.0,93.6,y=960)
    whoosh(4,8.9,14,19.6);follow(94.2,97.0,'✨ <b>All the best</b> Class 10! 🎯',98.0)
