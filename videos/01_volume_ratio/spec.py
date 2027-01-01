Y0,H=408,1222
TITLE=('Volume Ratio','का जुगाड़ 🧠');MUSIC=(100,0)
LAST=139.3
FRONT=[(0,15.7),(133.4,999)]
C={0:"Hello *Class 10* 👋",1:"*नया साल*, नया जोश, और नए questions ⚡",2:"आज आपके लिए *5 marks* का एक बहुत ही important|*Surface Area and Volumes* का question लेकर आया हूँ 💯",
3:"देखते हैं question कहता क्या है 👀",4:"Question कहता है: a *cylinder*",5:"and a *cone* have the same *radius* of base",6:"and *height*",7:"equal to the *diameter* of the base.",
8:"Question कहता है कि भाई *cylinder* और *cone*|की जो *radius* है वो *same* है",9:"और इन दोनों की जो *height* है",10:"वो इनके *diameter* के बराबर है",
11:"उसके बाद बोलता है: if a",12:"*sphere*",13:"of radius equal to the|*base radius* of cylinder",14:"is taken, find the *ratio*|of the *volumes* of cylinder,",15:"*cone* and *sphere* 🔍",
16:"अब कहता है कि इसकी *radius* इसके बराबर है",17:"तो अगर मैं इसकी radius *r* लेता हूँ,",18:"तो इसकी भी radius *r* हो जाएगी|और इसकी भी radius *r* हो जाएगी",
19:"उसके बाद मुझे question में बोला था कि भाई|इसकी जो *height* है वो इसके *diameter* के बराबर होगी",20:"अब इसकी diameter *2r* है,|यानी यहाँ पर मेरे पास इसकी height *2r* आ जाएगी",21:"इसकी भी height आ जाएगी *2r* ✅",
22:"अब question ने बोला है तीनों की|*volume* का *ratio* निकालना है",23:"तो *cylinder* की volume का जो formula होता है",24:"वो होता है *πr²h*",25:"*Cone* की volume का formula होता है|*⅓ πr²h*",26:"और *sphere* की volume का formula होता है",27:"*4/3 πr³*",
28:"अब अगर हम ध्यान से देखें, *π*",29:"*π* और *π* cancel out हो गया है ✂️",30:"और बाकी चीज़ों की value अगर मैं put करूँ,|तो यहाँ पर *r²* तो *r²* ही है",31:"और *h* है यहाँ पर *2r*",32:"उसके बाद *⅓* into *r²* into|इसका भी h जो है वो है *2r*",33:"और यहाँ पर आ जाएगा *4/3 r³*",
34:"अब अगर मैं इनको multiply करूँ,|तो ये आ जाएगा *2r³*",35:"is to, यहाँ पर भी यही आ जाएगा *2r³ upon 3*|और यहाँ पर भी यही आ रहा है *4 upon 3 r³*",36:"*r³* से *r³* से *r³* cancel out हो जाएगा ✂️",37:"अब अगर मैं तीनों का *LCM* लूँ,|जो कि आ जाएगा *3*",
38:"तो मेरा final जो answer आएगा,|वो आएगा *6* is to",39:"*2* is to *4*",40:"अब इसको भी *simplest form* में अगर मैं करता हूँ",41:"*2* से divide, तो answer आ जाएगा *3*",42:"is to *1*",43:"is to *2* 🎯",44:"यही है आपकी",45:"तीनों figures की *volume* की *ratio* ✅",
46:"ऐसे *hots* और *important questions* के लिए",47:"आप channel को ज़रूर *follow* करिए 🔔",48:"*All the best!* ✨"}
SHOTS=[(0,1,1.035,0,800,0),(4.1,1.05,1.08,540,800,0),(7.6,1,1.04,540,800,0),(14,1.06,1.09,540,800,0),(15.9,1,1.0,0,600,.4),(42.9,1.0,1.04,0,700,.5),(66.9,1.04,1.08,0,1000,.5),(86.2,1.06,1.10,0,1100,.5),(101.6,1.08,1.13,0,1300,.5),(117.6,1.1,1.16,0,1400,.5),(129.3,1.0,1.03,0,800,.5),(133.8,1,1.04,540,800,.3),(138.8,1.05,1.08,540,800,0)]
CY,CO,SP_=(128,630,290,872),(366,630,540,892),(594,606,832,836)
def gfx(k):
    from kit import el,hl,r,fr,st,hook,eq,card,note,final,burst,step,whoosh,follow,sf,G,Y
    R2='r<sup>2</sup>';R3='r<sup>3</sup>'
    step(0,0,'🎓 Class 10 • Surface Area & Volumes');step(15.9,0,'❓ <b>QUESTION</b> — ध्यान से पढ़ो');step(42.9,1,'Figure पर values लिखो');step(66.9,2,'Volume के formulas');step(86.3,3,'Values put करो');step(111.2,4,'LCM लेकर simplify');step(129.4,99,'✅ <b>DONE!</b> Exam में ऐसे ही लिखो')
    st('👋 Class 10 वालो!',2.6,4.1,x=350,rot=-5);st('नया साल, नया जोश ⚡',4.3,7.5,c='w',rot=3);hook('<em>5</em> MARKS','Surface Area & Volumes 💯',8.3,13.9);st('एक बार समझो, पक्का याद! 🧠',14.1,15.8,c='w',rot=2)
    hl((139,434,292,474),17.2,23.9);hl((386,434,476,474),18.2,23.9,G);hl((104,472,852,510),21.2,27.5);hl(CY,24.9,30.9,Y);hl(CO,25.6,30.9,G)
    card('<label>GIVEN</label>radius same &nbsp;•&nbsp; <i>h</i> = <em>2r</em>',28,31.6)
    hl((866,466,1008,506),33.4,37.6);hl(SP_,34.5,41,'#ff5d8f');hl((146,546,470,588),39.0,42.8,G)
    card('<label>FIND</label>Cylinder : Cone : Sphere<p>Volume का ratio = <em>?</em></p>',38.6,42.8)
    for i,(b,t) in enumerate(((CY,46.5),(CO,48.4),(SP_,50))):hl(b,t,51.5,(Y,G,'#ff5d8f')[i],s='ding')
    eq('radius = <em>r</em>',46.8,52.2,'whoosh','drop');eq(f'<i>h</i> = diameter = <em>2r</em>',53.3,63.7,'whoosh');hl(CY,58.5,61.5,s='ding');hl(CO,61.8,63.6,G,s='ding')
    eq(f'V<sub>1</sub> : V<sub>2</sub> : V<sub>3</sub> = <em>?</em>',64,66.9)
    eq(r(69.5,f'<em>π{R2}h</em>')+' : '+r(74.9,f'{fr("1","3")}π{R2}h')+' : '+r(79.5,f'<em>{fr("4","3")}π{R3}</em>'),67,82.6,'whoosh')
    eq(f'<k>π</k>{R2}h : {fr("1","3")}<k>π</k>{R2}h : {fr("4","3")}<k>π</k>{R3}',82.7,86.3,None);sf(84,'swish')
    eq(r(89.4,f'{R2}×<em>2r</em>')+' : '+r(95,f'{fr("1","3")}{R2}×<em>2r</em>')+' : '+r(99.3,f'{fr("4","3")}{R3}'),86.4,101.7,'whoosh')
    eq(r(103.6,f'2{R3}')+' : '+r(106.4,fr(f'2{R3}','3'))+' : '+r(109,fr(f'4{R3}','3')),101.8,111.2,'whoosh')
    eq(f'2<k>{R3}</k> : {fr("2","3")}<k>{R3}</k> : {fr("4","3")}<k>{R3}</k>',111.3,114.5,None);sf(112.5,'swish')
    eq(f'LCM = <em>3</em> &nbsp;→&nbsp; × 3',114.6,118.9);eq(r(119.3,'<em>6</em>')+' : '+r(120.8,'<em>2</em>')+' : '+r(121.5,'<em>4</em>'),119,124.6,'pop')
    eq('6 : 2 : 4 &nbsp;<b>÷ 2</b>',124.7,128.4);final('<em>3 : 1 : 2</em>',128.5,133.8,box=(158,1438,436,1546),label='CYLINDER : CONE : SPHERE')
    st('अपना time आ गया! 😎🔥',130.3,133.3,y=560)
    whoosh(4.1,7.6,14,15.8);follow(134.0,137.8,'✨ <b>All the best</b> Class 10! 🎯',138.8)
