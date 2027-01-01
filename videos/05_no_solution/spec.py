Y0,H=316,1274
LAST=63.85
TITLE=('Solution गायब?','पूरा सीन समझो 👻');MUSIC=(100,1)
FRONT=[(0,12.3),(59.8,999)]
C={0:"Hello *Class 10* students,|कैसे हो आप सब? 👋",1:"आज एक *linear equation* का *MCQ* का|एक बहुत ही *आसान सा* question लेकर आया हूँ,|तो चलिए देखते हैं आपसे होगा या नहीं होगा 😏",
2:"Question कहता है, the *system of equations*|this and this",3:"मुझे बताना है इसका *answer* क्या होगा 🤔",4:"तो सबसे पहले अगर मैं यहाँ से *ratio* निकालूँ|*a₁* by *a₂* की, तो वो हो जाएगी *2 upon 4*,|कट के ये हो जाएगी *1 upon 2* ✂️",
5:"अगर मैं यहाँ से *b₁* by *b₂* की ratio निकालूँ,|जो कि हो जाएगी *1 upon 2*, यानी|ये दोनों ratio तो *equal* हो गई हैं ✅",6:"और अगर *c₁* by *c₂* की ratio निकालूँ,|तो वो हो जाएगी *3 upon 5*",7:"यानी *a₁ upon a₂* तो बराबर है *b₁ upon b₂* के,|और *not equal* है *c₁ upon c₂* के ❌",
8:"यानी ये जो *lines* हो गईं, वो क्या होंगी?",9:"*Parallel lines*, और parallel lines के",10:"case में",11:"हमेशा मेरा जो answer आता है, वो आता है",12:"*No solution* 👻",13:"तो इसलिए इसका answer हो जाएगा",14:"Option number *A*, *no solution* ✅",15:"ऐसे *important questions* के लिए आप|channel को ज़रूर *follow* करिए 🔔|*All the best!* ✨"}
SHOTS=[(0,1,1.03,0,800,0),(5.25,1.05,1.1,0,800,0),(9.6,1,1.03,0,800,0),(12.6,1,1.0,0,600,.4),(19.5,1.0,1.06,0,750,.5),(27.3,1.05,1.1,0,900,.5),(34,1.07,1.13,0,1100,.5),(44.9,1.08,1.14,0,1300,.5),(55.4,1,1.02,0,700,.5),(60,1,1.05,0,800,.3)]
def gfx(k):
    from kit import el,hl,r,fr,st,hook,eq,card,note,final,burst,step,whoosh,follow,sf,G,Y
    a=fr('a₁','a₂');b=fr('b₁','b₂');c=fr('c₁','c₂')
    step(0,0,'🎓 Class 10 • Linear Equations • MCQ');step(12.6,0,'❓ <b>QUESTION</b> — ध्यान से पढ़ो');step(19.5,1,'तीनों ratios निकालो');step(38.4,2,'Ratios compare करो');step(44.9,3,'Lines कैसी हैं?');step(57.7,99,'✅ <b>ANSWER: (A) No solution</b>')
    st('👋 कैसे हो आप सब?',2.5,5.1,x=380,rot=-5);hook('आसान <em>MCQ</em>','Linear Equations • 1 Mark पक्का 💯',6.3,9.5);st('आपसे होगा या नहीं? 😏',9.7,12.4,c='w',rot=2)
    hl((543,335,768,394),14.5,19.3);hl((858,335,1036,394),15.3,19.3,G);hl((6,392,84,440),15.5,19.3,G)
    card('① 2x + y = 3<p>② 4x + 2y = 5</p>',14.4,19.4)
    eq(f'{a} = {fr("2","4")}'+r(25.3,f' = <em>{fr("1","2")}</em>'),20.5,27.3,'whoosh','drop')
    eq(f'{b} = '+r(30.2,f'<em>{fr("1","2")}</em>'),27.4,31.2,'whoosh');eq(f'{a} = {b} ✅',31.3,34,'ding');hl((108,636,380,775),31.3,33.8,G);hl((106,838,336,985),31.5,33.8,G)
    eq(f'{c} = '+r(36.9,f'<em>{fr("3","5")}</em>'),34.1,38.4,'whoosh');eq(f'{a} = {b}'+r(42.2,f' <em>≠</em> {c}'),38.5,47.4,'pop');hl((188,1176,592,1302),43.2,46.5,'#ff5d8f',s='ding')
    L='<svg style="position:static" width=420 height=150 viewBox="0 0 420 150"><line x1=20 y1=112 x2=300 y2=12 stroke=#FFD60A stroke-width=9 stroke-linecap=round /><line x1=120 y1=140 x2=400 y2=40 stroke=#00E0A4 stroke-width=9 stroke-linecap=round /></svg>'
    el('card',f'<label>PARALLEL LINES</label>{L}<p>कभी नहीं मिलेंगी 💔</p>',770,820,47.5,55.2,'pop',s='pop')
    eq('Parallel → '+r(53.5,'<em>No Solution</em> 👻','ding'),47.5,57.6,'whoosh')
    final('(A) <em>No Solution</em>',57.75,59.95,label='CORRECT OPTION',y=760);hl((4,434,530,516),57.9,60,G,s=None);st('ये तो गया! 😎🔥',58.3,59.9,y=950)
    whoosh(5.2,9.6,12.5);follow(60.2,62.6,'✨ <b>All the best</b> Class 10! 🎯',63.3)
