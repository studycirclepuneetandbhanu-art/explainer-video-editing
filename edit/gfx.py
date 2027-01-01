import json
from plan import m,N,FPS
from cam import cam
L=[];SF=[]
def sf(t,k,g=1): SF.append([t,k,g])
def el(cls,html,x,y,a,b,anim='pop',rot=0,s='pop',g=1):
    if 'top' in cls: html=f'<div>{html}</div>'
    a,b=m(a),m(b);L.append(dict(cls=cls,html=html,x=x,y=y,a=a,b=b,anim=anim,rot=rot))
    if s: sf(a,s,g)
def r(t,h,s='tick'):
    if s: sf(m(t),s,.8)
    return f'<span class=r data-t="{m(t):.3f}">{h}</span>'
def hl(x0,y0,x1,y1,a,b,c='#FFD60A',s=None):
    L.append(dict(hl=[x0,y0-356,x1,y1-356],a=m(a),b=m(b),c=c)); 
    if s: sf(m(a),s,.7)
fr=lambda a,b:f'<span class=fr><span>{a}</span><span>{b}</span></span>'
XB='<span class=bar>x</span>'; S=lambda b,i:f'<i>{b}</i><sub>{i}</sub>'
fi,ui,xi,di=S('f','i'),S('u','i'),S('x','i'),S('d','i'); f1,f2=S('f','1'),S('f','2'); SG='<b class=sg>Σ</b>'
LO=1260; TOP=292
# intro
el('st y','👋 Class 10 वालो!',350,1290,2.8,4.55,rot=-5)
el('st w','🎉 Happy New Year!',620,1290,4.7,6.25,rot=3,s='chime2')
el('st y','नया साल, नया जोश ⚡',540,1300,7.2,10.7,rot=-3)
el('big','<em>5</em> MARKS<small>Statistics का जोशीला question 💯</small>',540,1275,11.6,15.5,'slam',rot=-3,s='boom')
el('card q',f'{f1} = <em>?</em><u></u>{f2} = <em>?</em>',540,1290,15.7,18.2,'pop',s='pop')
# question
hl(170,374,304,416,18.6,25.5,s='tick'); hl(350,424,424,470,21.3,25.5,'#00E0A4',s='ding'); hl(306,474,382,524,24.3,25.55,s='tick'); hl(466,474,534,524,24.8,25.55,s='tick')
el('card',f'<label>GIVEN</label>{XB} = 91 <u></u> <label>FIND</label>{f1} , {f2}',540,LO,21.3,25.5,'rise',s='whoosh')
# table
hl(195,560,440,972,26.3,28.9,s='tick'); hl(710,560,888,972,27.6,28.9,'#00E0A4',s='tick')
el('card',f'<label>CLASS MARK</label>{xi} = {fr("lower + upper","2")}'+r(35.5,'<p>0–30 → (0 + 30) ÷ 2 = <em>15</em></p>'),540,LO-15,31.3,37.7,'rise',s='whoosh')
hl(410,560,513,972,37.9,41.5,s='ding')
el('note','<b class=cr>✏️ Board correction</b>120–150 का x = <em>135</em> &nbsp;•&nbsp; 150–180 का x = <em>165</em>',540,TOP,37.95,45.6,'drop',s='pop')
el('card',f'<label>ASSUMED MEAN</label><i>a</i> = <em>75</em>',540,LO,43.3,46.3,'rise',s='whoosh'); hl(406,734,514,797,43.6,49.2,s='ding')
el('card',f'<label>DEVIATION</label>{di} = {xi} − <i>a</i><div class=row>'+r(52.2,'<s>15 − 75 = <em>−60</em></s>')+r(55.2,'<s>45 − 75 = <em>−30</em></s>')+r(57.6,'<s>75 − 75 = <em>0</em></s>')+'</div>',540,LO,46.5,61.6,'rise',s='whoosh')
hl(514,560,604,972,59.3,61.7,s='ding')
el('card',f'<label>STEP DEVIATION</label>{ui} = {fr(di,"<i>h</i>")}'+r(66.9,'<u></u><i>h</i> = <em>30</em>'),540,LO,62.3,70.3,'rise',s='whoosh')
hl(602,560,706,972,68.5,70.4,s='ding')
hl(710,560,886,972,71.2,74.3); hl(602,560,706,972,72.0,74.3,'#00E0A4')
el('card',f'{fi} × {ui} = <em>{fi}{ui}</em>',540,LO,71.2,76.5,'rise',s='whoosh'); hl(884,560,1042,972,74.4,76.6,s='ding')
el('card g',f'{SG} {fi}{ui} = <em>40 + 2{f2}</em>',540,LO,76.7,78.7,'rise',s='pop'); hl(876,972,1048,1036,76.8,78.9,'#00E0A4')
# mean formula / substitution
el('card top',f'{XB} = <i>a</i> + '+r(83.1,f'( {fr(f"{SG}{fi}{ui}",f"{SG}{fi}")} )')+r(87.6,' × <i>h</i>'),540,TOP,80.6,88.7,'drop',s='whoosh')
el('card top',r(88.9,'<em>91</em>',None)+' = '+r(91.2,'<em>75</em>')+' + '+r(97,f'( {fr(f"40 + 2{f2}",r(100.6,"150"))} )')+r(103.2,' × <em>30</em>'),540,TOP,88.8,104.45,'drop',s='whoosh')
el('card top',f'91 = 75 + ( {fr(f"40 + 2{f2}","<k>150</k>"+r(107.5,"<em> 5</em>"))} ) × <k>30</k>',540,TOP,104.5,108.3,'swap',s=None); sf(m(106),'swish',1)
el('card top','91 − 75 = '+r(114.6,'<em>16</em>','ding'),540,TOP,108.4,115.65,'swap',s='whoosh')
el('card top',f'16 = {fr(f"40 + 2{f2}","5")}',540,TOP,115.7,120,'swap',s='pop')
el('card top',r(120,'16 × 5 = ',None)+r(122.2,f'<em>80</em> = 40 + 2{f2}'),540,TOP,120.05,124.9,'swap',s='whoosh')
el('card top',f'80 − 40 = 2{f2}',540,TOP,125,127.3,'swap',s='pop')
el('card top',f'40 = 2{f2}',540,TOP,127.4,132.9,'swap',s='pop')
el('card top ans',f'{f2} = <em>20</em> ✅',540,TOP,133.0,141.4,'slam',s='chime')
hl(600,1290,796,1390,134.0,135.4,'#00E0A4')
el('st y','एकदम makkhan! 🧈😎',540,1345,133.5,136.4,rot=-4)
# f1
el('st w','अब f₁ का जुगाड़ 🧠',540,1345,136.6,138.9,rot=3)
hl(710,560,886,1034,139,143,s='tick')
el('card top',f'{SG}{fi} = <em>150</em>',540,TOP,141.45,143.0,'swap',s='pop')
el('card top',r(143.1,'12+21+52+11 = <em>96</em>',None),540,TOP,143.05,145.2,'swap',s='whoosh')
el('card top',f'96 + {f1} + {f2} = 150',540,TOP,145.3,163.6,'swap',s='pop')
el('card top',f'96 + {f1} + <em>20</em> = 150',540,TOP,163.65,167,'swap',s='pop')
el('card top',f'<em>116</em> + {f1} = 150',540,TOP,167.05,168.9,'swap',s='pop')
el('card top',f'{f1} = 150 − 116'+r(171.3,' = <em>34</em>'),540,TOP,168.95,174.3,'swap',s='whoosh')
sf(m(172.4),'riser',.8)
el('final',f'<label>FINAL ANSWER</label><div>{f1} = <em>34</em><u></u>{f2} = <em>20</em></div>',540,330,174.45,176.9,'slam',s='chime')
sf(m(174.45),'boom',.7); hl(600,1290,796,1390,174.6,175.7,'#00E0A4'); hl(714,1516,914,1606,174.6,175.7,'#FFD60A')
el('st y','खेल खतम, marks पक्के! 🎯💯',540,500,174.9,176.1,rot=-3)
# follow
tap=m(178.6)
end=(N/FPS)
L.append(dict(cls='follow',html='<img class=av src=logo.png><div class=ft><b>Puneet and Bhanu<br>Study Circle</b><span>ऐसे और questions के लिए</span></div><div class=btn><span class=b1>Follow</span><span class=b2>Following ✓</span></div><div class=bell>🔔</div><div class=hand>👆</div>',x=540,y=1290,a=m(177.0),b=end+1,anim='rise',rot=0,tap=tap))
sf(m(177.0),'whoosh');sf(tap,'click',1.2);sf(tap+.12,'chime2',1)
el('note xl','✨ <b>All the best</b> &nbsp;•&nbsp; Happy New Year 🎉',540,TOP,180,190,'drop',s='pop')
conf=[[m(4.75),540,1290],[m(133.1),540,300],[m(174.5),540,500],[m(180.9),540,1290]]
steps=[(0,0,'🎓 Class 10 • Statistics • <b>5 Marks</b>'),(18.3,0,'❓ <b>QUESTION</b> — ध्यान से पढ़ो'),(25.7,1,f'Class mark {xi} निकालो'),(39.9,2,f'Deviation {di} = {xi} − a'),(61.9,3,f'Divide by h → {ui}'),
(70.5,4,f'Multiply → {fi}{ui} & total'),(78.9,5,'Mean formula लगाओ'),(104.5,6,f'Solve करके {f2} निकालो'),(135.5,7,f'Total 150 से {f1} निकालो'),(174.45,8,'✅ <b>DONE!</b> Exam में ऐसे ही लिखो')]
for s in steps[2:9]: sf(m(s[0]),'whoosh',.5)
for t in (4.6,6.3,10.8,15.6): sf(m(t),'whoosh',.45)
sf(m(18.2)-.1,'whoosh',1)
P=json.load(open('plan.json'))
json.dump(dict(L=L,conf=conf,caps=P['caps'],steps=[[m(a) if a else 0,b,c] for a,b,c in steps],cam=[cam(i/FPS) for i in range(N)],N=N),open('gfx.json','w'),ensure_ascii=False)
print(len(L));json.dump(SF,open('sfx.json','w'))
