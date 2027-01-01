Y0,H=246,1280
BADGE=(0,236,186,314)
LAST=93.7
TITLE=('Triangle वाला','Easy Peasy 😎');MUSIC=(96,0)
FRONT=[(0,9.0),(86.9,999)]
C={0:"कैसे हो भाई *10th* के बच्चो? 👋|एक important *Triangles* chapter का|एक *MCQ* लेके आया हूँ 🔺",1:"देखते हैं question कहता क्या है 👀",2:"In the given figure *DE parallel* to *BC*,|भाई ये दोनों lines आपको *parallel* दी हुई हैं",3:"*AD, DB, AE, EC*, इन sides की मुझे|value दी हुई है, और आपको *x* की value निकालनी है 🤔",
4:"अब मुझे पता है, भाई अगर triangle के अंदर|line *parallel* होती है, तो मैं *BPT* use कर सकता हूँ 💡",5:"यानी *x + 1* upon *x − 2*|की जो ratio है",6:"वही ratio *x + 2* upon *x − 3*|की हो जाएगी",7:"*Cross multiply* करें तो *(x + 1)* into *(x − 3)*|is equal to *(x + 2)* into *(x − 2)* हो जाएगा ✖️",
8:"*Distribution* से अगर इसको solve करूँ,|तो *x* into *x*, *x²* हो जाएगा,|*x* into *−3*, *−3x* हो जाएगा",9:"*1* into *x*, *x* हो गया,|और *1* into *−3*, *−3* हो जाएगा",10:"यहाँ पर *(a + b)(a − b)*,|*a² − b²* होता है",11:"जो कि हो जाएगा *x² − 4*",
12:"अब अगर हम ध्यान से देखें, दोनों side *x²*,|*x²* cancel out हो जाएगा ✂️",13:"इन दोनों को मैं solve करूँ, तो ये हो जाएगा|*−2x − 3* is equal to *−4*",14:"*−3* वहाँ जाके *plus* हो जाएगा,|तो *−2x* is equal to *−4 + 3*",15:"तो *−2x* is equal to *−1*",
16:"*Minus* से *minus* cancel out हो गया,|*x* की value आ जाएगी *1 upon 2*",17:"यानी *x* मेरा final दे रहा है|answer *0.5* 🎯",18:"जो कि हो गया है *option number B* ✅",19:"ऐसे *important questions* के लिए channel को|*follow* करिए, *support* करिए,|*मेहनत* आपके लिए दबा के करेंगे 💪",20:"*All the best!* ✨"}
SHOTS=[(0,1,1.05,0,800,0),(4.9,1.05,1.09,0,800,0),(9.3,1,1.0,0,600,.4),(21.3,1.0,1.04,540,300,.5),(34.3,1.02,1.06,540,900,.5),(42.5,1.04,1.09,300,1000,.5),(60.1,1.06,1.11,300,1150,.5),(74.1,1.08,1.14,300,1300,.5),(84.5,1,1.02,0,700,.5),(87.1,1,1.05,0,800,.3)]
AD,AE,DB,EC=(700,312,768,350),(892,312,960,350),(620,414,690,452),(978,414,1046,452)
def gfx(k):
    from kit import el,hl,r,fr,st,hook,eq,card,note,final,burst,step,whoosh,follow,sf,G,Y
    x='<i>x</i>';x2='<i>x</i><sup>2</sup>';P='#ff5d8f';q=dict(y=615)
    step(0,0,'🎓 Class 10 • Triangles • MCQ');step(9.3,0,'❓ <b>QUESTION</b> — ध्यान से पढ़ो');step(21.4,1,'BPT लगाओ');step(34.4,2,'Cross multiply');step(42.5,3,'दोनों sides खोलो');step(60.1,4,'x निकालो');step(84.55,99,'✅ <b>ANSWER: (B) 0.5</b>')
    st('👋 10th के बच्चो!',2.3,4.8,x=350,rot=-5);hook('1 <em>MCQ</em>','Triangles का important सवाल 🔺',5,7.3);st('Question क्या बोलता है? 👀',7.45,9.2,c='w',rot=2)
    hl((420,332,530,386),10.5,14.3,P);hl((742,378,924,410),10.8,14.3,P,s='ding');hl((672,470,1004,504),11.4,14.3,P,s='ding')
    for i,(b,t) in enumerate(((AD,14.7),(DB,15.5),(AE,16.3),(EC,17.2))):hl(b,t,21.2,(Y,G)[i>1],s='ding')
    card(f'DE ∥ BC<p>{x} = <em>?</em></p>',12.3,21.2)
    card(f'<label>BPT (THALES THEOREM)</label>{fr("AD","DB")} = {fr("AE","EC")}',22.8,34.2);hl(AD,26.3,34);hl(DB,27.3,34);hl(AE,31,34,G);hl(EC,32.2,34,G)
    eq(r(26.1,fr(f'{x} + 1',f'{x} − 2'))+' = '+r(30.6,fr(f'{x} + 2',f'{x} − 3')),26.0,34.3,'whoosh',**q)
    eq(r(35.8,f'({x}+1)')+r(37.2,f'({x}−3)')+' = '+r(39.3,f'({x}+2)')+r(40.6,f'({x}−2)'),34.4,42.4,'whoosh',**q)
    eq(r(45.4,x2)+r(48,f' − 3{x}')+r(50.3,f' + {x}')+r(52.8,' − 3'),42.5,53.9,'whoosh',**q)
    eq(f'(a+b)(a−b) = <em>a² − b²</em>',54,57.6,'ding',**q);eq(f'({x}+2)({x}−2) = <em>{x2} − 4</em>',57.7,60.0,'pop',**q)
    eq(f'<k>{x2}</k> − 2{x} − 3 = <k>{x2}</k> − 4',60.1,65.3,None,**q);sf(61.2,'swish');eq(f'−2{x} − 3 = −4',65.4,68.9,'pop',**q);eq(f'−2{x} = −4 <em>+ 3</em>',69,74,'whoosh',**q);eq(f'−2{x} = −1',74.1,77,'pop',**q)
    eq(f'{x} = '+r(79.3,f'<em>{fr("1","2")}</em>'),77.1,82,'whoosh',**q);eq(f'{x} = <em>0.5</em> ✅',82.1,84.5,'ding','slam',extra='ans',y=615);hl((311,1418,562,1522),82.6,84.5,G,s=None)
    final('(B) <em>0.5</em>',84.6,87.0,label='CORRECT OPTION',y=930);hl((6,612,582,692),84.9,87.1,G,s=None);st('Easy peasy! 🍋😎',85.4,86.9,y=1130)
    whoosh(4.9,7.4,9.2);follow(87.4,89.6,'✨ <b>All the best</b> Class 10! 🎯',93.2)
