"""Cuts + captions for the video in the current folder (reads spec.py, vad.json)."""
import json,sys,os
sys.path.insert(0,os.getcwd())
import spec
V=json.load(open('vad.json'));SP=getattr(spec,'SPEED',1.0);FPS=30;C=spec.C
V=[getattr(spec,'FIX',{}).get(i,v) for i,v in enumerate(V)]
keep=[i for i in range(len(V)) if i in C]
S=[]
for i in keep:
    s,e=V[i];p=V[i-1][1] if i else 0;n=V[i+1][0] if i+1<len(V) else e+9
    a=max(s-.09,(p+s)/2);b=min(e+.15,(e+n)/2)
    if S and i-1 in keep and a-S[-1][1]<.05:S[-1][1]=b
    else:S.append([a,b])
LAST=getattr(spec,'LAST',V[keep[-1]][1]+.25)   # last good source frame, held under the follow sticker
S[-1][1]=V[keep[-1]][1]+getattr(spec,'TAIL',1.7)*SP
out=[];t=0
for a,b in S:
    n=round((b-a)/SP*FPS);out.append([a,a+n*SP/FPS,t,n]);t+=n
N=t;DUR=N/FPS
def m(x):
    for a,b,f,n in out:
        if x<a:return f/FPS
        if x<=b:return f/FPS+(x-a)/SP
    return N/FPS
caps=[]
for i in keep:
    s,e=V[i];ch=C[i].split('|')
    if ch==['']:continue
    w=[len(c.replace('*',''))+3 for c in ch];T=sum(w);x=s
    for c,k in zip(ch,w):
        d=(e-s)*k/T;caps.append([m(x),m(x+d),c]);x+=d
k=0
while k<len(caps)-1:      # join one-word captions to the next
    if k and '*' in caps[k][2] and len(caps[k][2])<11 and len(caps[k-1][2])<42 and caps[k][0]-caps[k-1][1]<.6:caps[k-1]=[caps[k-1][0],caps[k][1],caps[k-1][2]+' '+caps[k][2]];caps.pop(k);continue
    if len(caps[k][2])<7 and caps[k+1][0]-caps[k][1]<.5 and len(caps[k+1][2])<45:caps[k+1]=[caps[k][0],caps[k+1][1],caps[k][2]+' '+caps[k+1][2]];caps.pop(k)
    else:k+=1
for k in range(len(caps)-1):
    if caps[k+1][0]-caps[k][1]<.4:caps[k][1]=caps[k+1][0]
if __name__=='__main__':
    json.dump(dict(edl=out,N=N,caps=caps,SP=SP,LAST=LAST),open('plan.json','w'),ensure_ascii=False);print(os.path.basename(os.getcwd()),'%.1fs'%DUR,len(out),'cuts')
