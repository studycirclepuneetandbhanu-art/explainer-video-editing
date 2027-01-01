from plan import m,N,FPS,spec
from fmt import V,SHOTS
Y0=spec.Y0;H=spec.H
SH=sorted(SHOTS);T=[m(s[0]) if k else 0 for k,s in enumerate(SH)]+[N/FPS]
def st(i,t):
    s=SH[i];u=min(1,max(0,(t-T[i])/max(.1,T[i+1]-T[i])));return [s[1]+(s[2]-s[1])*u,s[3],s[4]]
def cam(t):
    i=max(k for k in range(len(SH)) if T[k]<=t+1e-6);a=st(i,t);d=SH[i][5]
    if d and t-T[i]<d:
        u=(t-T[i])/d;u=u*u*u*(u*(6*u-15)+10);b=st(i-1,T[i]);a=[b[j]+(a[j]-b[j])*u for j in range(3)]
    z,cx,cy=a;cy-=Y0;cx=min(max(cx,540/z),1080-540/z);cy=min(max(cy,V/2/z),H-V/2/z)
    return z,540-cx*z,V/2-cy*z
