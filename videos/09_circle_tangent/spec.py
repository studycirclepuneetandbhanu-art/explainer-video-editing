Y0,H=280,1274
BADGE=(0,246,182,330)
LAST=101.15
TITLE=('Circle Theorem','का भौकाल 💥');MUSIC=(100,2)
FRONT=[(0,9.6),(93.6,999)]
C={0:"Hello *Class 10* 👋",1:"आज आपके लिए *Circles* chapter का एक|बहुत *important question* लेकर आया हूँ ⭕",2:"देखते हैं question कहता क्या है 👀",3:"If *PQR* is a *tangent*",4:"to a *circle* at *Q*,|दिख रहा है *tangent* है",5:"whose *centre* is *O*,",6:"*AB* is a *chord* parallel to *PR*,|ये दोनों *parallel* हैं",
7:"Angle *BQR* *70°* आपको दिया हुआ है,|तो आपको बताना है *AQB* कितना होगा 🤔",8:"*AQB* आपका ये वाला angle हो जाता है 👉",9:"कैसे निकालेंगे? *Easy* सा है, ध्यान से देखिए.|सबसे पहले, क्योंकि ये वाला angle इसके *बराबर* हो जाएगा,|क्योंकि ये दोनों lines *parallel* हैं|और *alternate interior angle* बना",
10:"इसलिए angle जो *ABQ* है, वो आपका|बराबर हो जाएगा angle *BQR* के, यानी *70°* ✅",11:"Reason क्या हो जाएगा इसका? *Alternate*",12:"*interior*",13:"*angle*",14:"ठीक है? उसके बाद ये वाला angle|हमेशा *इसके भी बराबर* होता है, इस theorem का|नाम होता है *alternate segment theorem* 💡",
15:"यानी जो आपका angle *QAB* है",16:"वो *बराबर* हो जाता है",17:"angle *BQR* के",18:"ये भी *70°* हो जाएगा ✅",19:"इसका reason है",20:"*alternate*",21:"*segment*",22:"*theorem*",
23:"अब क्योंकि इस *triangle* के मुझे दोनों angle|पता चल चुके हैं, तो by *angle sum property*|ये angle भी आ जाएगा, यानी *70°*",24:"plus *70°* plus angle *AQB* की जो value आएगी,|वो आ जाएगी *180°* के बराबर,|यहाँ से आपके पास angle *AQB* आ जाएगा",25:"*180° − 140°*, यानी answer आ गया *40°* 🎯",
26:"अब ये जो option number है,|वो है *option number D* ✅",27:"बहुत *important question* है,|*99%* बच्चे इस question को *गलत* करेंगे ❌",28:"ऐसे *important questions* के लिए|channel को ज़रूर *follow* करिए 🔔",29:"*All the best!* ✨"}
SHOTS=[(0,1,1.03,0,800,0),(4,1.05,1.1,0,800,0),(8.2,1,1.03,0,800,0),(9.85,1,1.0,0,600,.4),(20.4,1.0,1.06,1080,420,.5),(27.4,1.05,1.12,1080,450,.5),(35.6,1.0,1.03,540,850,.5),(47.8,1.03,1.1,1080,500,.5),(54.2,1.0,1.03,540,900,.5),(72.1,1.02,1.06,1080,900,.5),(79.3,1.04,1.1,0,1150,.5),(91,1,1.02,0,700,.5),(93.7,1,1.05,0,800,.3)]
SHOTS45=[(0,1,1.02,0,829,0),(4,1.01,1.03,0,829,0),(8.2,1,1.03,0,0,0),(9.85,1,1.0,0,0,.4),(20.4,1,1.02,1080,0,.5),(35.6,1,1.01,540,0,.5),(79.25,1.03,1.07,0,1500,.5),(91,1,1.01,0,0,.5),(93.7,1,1.03,0,829,.3)]
def gfx(k):
    from kit import el,hl,r,fr,st,hook,eq,card,note,final,burst,step,whoosh,follow,sf,G,Y
    P='#ff5d8f';A=(752,326,818,382);B=(840,326,902,382);Q=(788,440,864,516);R7=(872,462,936,508);q=dict(y=640)
    step(0,0,'🎓 Class 10 • Circles • MCQ');step(9.85,0,'❓ <b>QUESTION</b> — ध्यान से पढ़ो');step(27.5,1,'Alternate interior angles');step(47.8,2,'Alternate segment theorem');step(72.1,3,'Angle sum = 180°');step(91.2,99,'✅ <b>ANSWER: (D) 40°</b>')
    st('👋 Hello Class 10!',2.7,3.9,x=380,rot=-5);hook('1 <em>MCQ</em>','Circles का बहुत important सवाल ⭕',4.3,8.1);st('चलो फोड़ते हैं 💥',8.3,9.75,c='w',rot=2)
    hl((594,500,1054,524),10.6,15.8,Y,s='ding');hl((720,304,926,326),16.4,20.1,P,s='ding');hl((594,500,1054,524),17.9,20.1,P)
    hl(R7,20.9,47.5,Y,s='ding');hl(Q,23.6,27.3,G,s='ding')
    card('<label>GIVEN</label>AB ∥ PR &nbsp;•&nbsp; ∠BQR = <em>70°</em>',18.5,23.3);card('<label>FIND</label>∠AQB = <em>?</em>',23.4,30)
    hl(B,30.6,47.5,G,s='ding');card('<label>AB ∥ PR</label>Alternate interior angles <em>बराबर</em> 🟰',31,38)
    card('∠ABQ = ∠BQR'+r(40.4,' = <em>70°</em>','ding'),38.1,47.5)
    hl(R7,48.5,71.5,Y);hl(A,49.2,71.5,P,s='ding');card('<label>ALTERNATE SEGMENT THEOREM</label>Tangent-chord का angle = सामने वाला angle',50.8,58,s='ding')
    card('∠QAB = ∠BQR'+r(62.4,' = <em>70°</em>','ding'),58.1,71.9)
    hl(A,72.3,78,G);hl(B,72.3,78,G);hl(Q,76,79,Y,s='ding')
    card('△ के angles का sum = <em>180°</em>',75.2,79.2,y=670 if k.F45 else 1350);card(r(79,'70°')+r(79.4,' + 70°')+r(80.6,' + ∠AQB')+r(83,' = <em>180°</em>'),79.25,87.2,y=1380)
    card('∠AQB = 180° − 140°'+r(89.9,' = <em>40°</em>','ding'),87.3,91.1,y=1380);hl((556,1186,682,1286),90.0,91.4,G,s=None)
    final('(D) <em>40°</em>',91.9,93.65,label='CORRECT OPTION',y=880);hl((518,722,1042,804),91.9,93.6,G,s=None);hl(Q,92,93.6,G,s=None)
    hook('<em>99%</em>','बच्चे यहाँ गलत करेंगे ❌ पर आप नहीं! 😎',94.1,97.4);whoosh(4,8.2,9.8);follow(97.7,99.6,'✨ <b>All the best</b> Class 10! 🎯',100.7)
