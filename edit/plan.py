import json
V=json.load(open('vad.json')); SP=1.5; FPS=30
DROP=set(range(42,48))
# captions: '|' splits chunks, *word* = accent
C={0:"Hello *Class 10* students 👋",1:"*Happy New Year* to all of you! 🎉",2:"I hope नया साल आपके जीवन में|नया *जोश* लेकर आएगा ⚡",
3:"और आज एक *जोशीला* question|*5 marks* का, *stats* का मैं लेकर आया हूँ 💯",4:"तो चलिए देखते हैं|question कहता क्या है 👀",
5:"If the *mean* of the following|frequency distribution is *91*,",6:"find the missing|frequencies *f₁* and *f₂* 🔍",
7:"अब यहाँ पर आपको *class interval* दिया हुआ था|और *frequency* दी हुई थी",8:"सबसे पहले हम बनाते हैं *xᵢ*",
9:"*xᵢ* का मतलब होता है class interval की|बीच की value, यानी *lower limit*",10:"plus *upper limit* divided by *2*",
11:"तो *xᵢ* मैंने सबकी निकाल दी है ✅",12:"उसके बाद हम निकालते हैं *dᵢ*",
13:"*dᵢ* का मतलब, यहाँ से हम एक value|*assume* करते हैं, जिसको हम बोलते हैं *a*",14:"और",15:"*dᵢ* का formula होता है *xᵢ − a*",
16:"इन सबको मैं इससे *minus* करता चलूँ,|यानी *15 − 75 = −60*",17:"*45 − 75 = −30*",18:"*75 − 75 = 0*",
19:"and so on, ये सारी values|मेरे पास आ जाएँगी",20:"अब इस *dᵢ* को मैं *height* of class interval|से *divide* करता हूँ ➗",
21:"यहाँ पर height of class interval|मुझे *30* दी हुई है",22:"तो मेरी respective values ये आ जाएँगी",
23:"अब इन values को मैं *fᵢ* से multiply करता हूँ ✖️|तो मेरे पास *fᵢuᵢ* की respective values आ जाती हैं",24:"और मैं फिर इनका *total* कर देता हूँ ➕",
25:"अब बात करेंगे *mean* के formula की,|तो mean का formula होता है *a* plus",26:"bracket *Σfᵢuᵢ*",27:"upon *Σfᵢ* into *h*",
28:"*Mean* मुझे *91* दिया हुआ है,|*a* को मैंने *75* assume कर लिया",29:"और यहाँ पर मैंने *Σfᵢuᵢ*",30:"की value put करी है,",
31:"*40 + 2f₂* upon *Σfᵢ* भी आपको|question में दिया हुआ है *150*",32:"into *height* of class interval, यानी *30*",
33:"अब suppose यहाँ से *0 से 0* हम काटते हैं|और *3* को इससे काटें, *5* ✂️",
34:"यहाँ पर आपके पास आ जाएगा *75*, इधर आके *minus* हो जाएगा|तो जब *91* में से *75* minus करेंगे, तो आ जाएगा *16*",
35:"is equal to *40 + 2f₂* upon *5*",36:"*5* इधर आके *cross multiply* हो जाएगा,|*80* is equal to *40* plus",37:"*2f₂*, *40* इधर जाके|*minus* हो जाएगा",
38:"तो हो जाएगा *40 = 2f₂*",39:"*2* से ये कटेगा और finally आपके पास|*f₂* की value आ जाएगी, यानी *20* 🎯",
40:"अब बात करें *f₁* की, तो वो कैसे निकालेंगे? 🤔|मुझे पता है, इन सारी frequencies का sum *150* है",
41:"जब मैं इन सबका *sum* करता हूँ, तो मेरे पास आता है|*96 + f₁ + f₂ = 150*",
48:"*f₂* की मैं value put कर देता हूँ,|यानी यहाँ पर *20* put कर दिया",49:"*20* इसमें *plus* करूँगा तो ये हो जाएगा",
50:"*116*, और *116* इसमें *minus* करूँगा|तो मेरे पास answer आ जाएगा *34* 🔥",51:"यानी *f₁* का जो answer आ गया है,",52:"वो आ गया है *34* ✅",
53:"ऐसे *important questions* के लिए|हमारा channel ज़रूर *follow* करिए 🔔",54:"*All the best* and|*Happy New Year!* 🎉"}
keep=[i for i in range(len(V)) if i not in DROP]
S=[]
for i in keep:
    s,e=V[i]
    p=V[i-1][1] if i else 0; n=V[i+1][0] if i+1<len(V) else 999
    a=max(s-.10,(p+s)/2); b=min(e+.16,(e+n)/2)
    if S and a-S[-1][1]<.06 and i-1 in keep: S[-1][1]=b
    else: S.append([a,b])
S[-1][1]=V[-1][1]+2.2   # tail for the follow sticker
# snap to output frames
out=[];t=0
for a,b in S:
    n=round((b-a)/SP*FPS); out.append([a,a+n*SP/FPS,t,n]); t+=n
N=t
def m(x):
    for a,b,f,n in out:
        if x<a: return f/FPS
        if x<=b: return f/FPS+(x-a)/SP
    return N/FPS
caps=[]
for i in keep:
    s,e=V[i]; ch=C[i].split('|'); w=[len(c.replace('*',''))+3 for c in ch]; T=sum(w); x=s
    for c,k in zip(ch,w):
        d=(e-s)*k/T; caps.append([m(x),m(x+d),c]); x+=d
# merge tiny "और" caption with the next one
j=next(k for k,c in enumerate(caps) if c[2]=='और'); caps[j+1]=[caps[j][0],caps[j+1][1],'और '+caps[j+1][2]]; caps.pop(j)
for k in range(len(caps)-1):
    if caps[k+1][0]-caps[k][1]<.35: caps[k][1]=caps[k+1][0]
E_={f'{x:.2f}':m(x) for x in []}
json.dump(dict(edl=out,N=N,caps=caps),open('plan.json','w'),ensure_ascii=False)
if __name__=='__main__': print(N/FPS,len(out),[ (round(a,2),round(b,2)) for a,b,_,_ in out]); print(max(len(c[2]) for c in caps), min(c[1]-c[0] for c in caps))
