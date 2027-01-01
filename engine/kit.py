"""Motion-graphics building blocks. All times are source-video seconds."""
import json
from plan import m,N,FPS,spec,caps
from cam import cam
from fmt import F45,IG,HD,V,FH,S,LOW,TOP,LST,LBIG
L=[];SF=[];conf=[];steps=[];fl=[]
OFF=spec.Y0
G='#00E0A4';Y='#FFD60A'
def sf(t,k,g=1,raw=0):SF.append([t if raw else m(t),k,g])
def el(cls,html,x,y,a,b,anim='pop',rot=0,s='pop',g=1):
    if 'top' in cls:html=f'<div>{html}</div>'
    if F45 and y not in (TOP,LOW,LST,LBIG):y=HD+min(y-190,V-125)     # explicit positions are written for 9:16
    L.append(dict(cls=cls,html=html,x=x,y=y,a=m(a),b=m(b),anim=anim,rot=rot))
    if s:sf(a,s,g)
def r(t,h,s='tick'):
    if s:sf(t,s,.8)
    return f'<span class=r data-t="{m(t):.3f}">{h}</span>'
def hl(box,a,b,c=Y,s='tick'):
    x0,y0,x1,y1=box;L.append(dict(hl=[x0,y0-OFF,x1,y1-OFF],a=m(a),b=m(b),c=c))
    if s:sf(a,s,.7)
fr=lambda a,b:f'<span class=fr><span>{a}</span><span>{b}</span></span>'
def st(t,a,b,x=540,y=None,c='y',rot=-3,s='pop'):el('st '+c,t,x,y or LST,a,b,rot=rot,s=s)
def hook(big,small,a,b):el('big',f'{big}<small>{small}</small>',540,LBIG,a,b,'slam',rot=-3,s='boom')
def eq(h,a,b,s='pop',anim='swap',y=TOP,extra=''):el('card top '+extra,h,540,y,a,b,anim,s=s)
def card(h,a,b,y=None,s='whoosh'):el('card',h,540,y or LOW,a,b,'rise',s=s)
def note(h,a,b,y=TOP):el('note',h,540,y,a,b,'drop',s='pop')
def final(h,a,b,label='FINAL ANSWER',y=330,box=None):
    el('final',f'<label>{label}</label><div>{h}</div>',540,y,a,b,'slam',s='chime');sf(a,'boom',.7);sf(a-1.3,'riser',.7);burst(a+.05,540,y+170)
    if box:hl(box,a+.15,b,G,s=None)
def burst(t,x=540,y=1000):conf.append([m(t),x,y])
def step(t,n,txt):
    steps.append([m(t) if steps else 0,n,txt])
    if n:sf(t,'whoosh',.5)
def whoosh(*ts):
    for t in ts:sf(t,'whoosh',.45)
def flash(*ts):
    """light sweep + whoosh on a scene change"""
    for t in ts:fl.append(m(t));sf(t,'whoosh',.6)
def follow(a,tap,wish=None,wa=None):
    T=m(tap)
    L.append(dict(cls='follow',html='<img class=av src=logo.png><div class=ft><b>Puneet and Bhanu<br>Study Circle</b><span>ऐसे और questions के लिए</span></div><div class=btn><span class=b1>Follow</span><span class=b2>Following ✓</span></div><div class=bell>🔔</div><div class=hand>👆</div>',x=540,y=HD+V-84 if F45 else HD+V-130 if IG else LOW+30,a=m(a),b=N/FPS+1,anim='rise',rot=0,tap=T))
    sf(a,'whoosh');sf(T,'click',1.2,1);sf(T+.12,'chime2',1,1)
    if wish:el('note xl',wish,540,TOP,wa,1e9,'drop',s='pop');L[-1]['b']=N/FPS+1;burst(wa+.3,540,LOW-60)
def save():
    if IG:
        for c in caps:c[2]=c[2].replace(' − ','\u00a0−\u00a0')      # keep maths on one line
    ns=max([s[1] for s in steps if s[1]<90] or [0])
    json.dump(dict(L=L,conf=conf,caps=caps,steps=steps,ns=ns,title=spec.TITLEIG if IG else spec.TITLE,IG=IG,fl=fl,VH=V,HD=HD,FH=FH,S=S,cam=[cam(i/FPS) for i in range(N)],N=N),open('gfx.json','w'),ensure_ascii=False)
    json.dump(SF,open('sfx.json','w'))
if __name__=='__main__':
    import kit;(spec.gfxig if IG else spec.gfx)(kit);kit.save()
