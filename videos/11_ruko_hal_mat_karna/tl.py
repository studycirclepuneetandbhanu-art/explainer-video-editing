import json
G=[.35,.25,.3,.2,.2,.4,.7,.7,.45,1.5,.2,2.0]; t=.12; S=[]
for i,g in enumerate(G):
    j=json.load(open(f'vo/f{i:02d}.json')); S.append(dict(s=round(t,3),d=j['d'],w=j['w'])); t+=j['d']+g
json.dump(dict(S=S,T=round(t,2)),open('tl.json','w')); open('tl.js','w').write('window.TL='+json.dumps(dict(S=S,T=round(t,2)))); print(t,[x['s'] for x in S])
