import os,sys
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import cv2,numpy as np
from numba import njit
sys.path.insert(0,os.getcwd())
os.environ['GLOG_minloglevel']='3'
import mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
import spec
ENG=os.path.dirname(os.path.abspath(__file__))
Y0,H=spec.Y0,spec.H; Y1=Y0+H; W=1080; BADGE=getattr(spec,'BADGE',None)
TINT,LIFT,BLK=getattr(spec,'TEACHER',((1,1,1),.52,0))   # teacher: B,G,R balance, face light, black point
class Seg:
    def __init__(s):
        s.m=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=ENG+'/dl/selfie.tflite'),output_confidence_masks=True,output_category_mask=False)); s.p=None
    def __call__(s,bgr,reset=False):
        r=s.m.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(cv2.resize(bgr,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)))
        k=np.squeeze(r.confidence_masks[-1].numpy_view()).astype(np.float32).copy()
        if s.p is not None and not reset: k=.6*k+.4*s.p
        s.p=k
        return k   # 540x960
yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32); yy/=H//8; xx/=W//8
B=np.stack([np.ones_like(xx),xx,yy,xx*xx,yy*yy,xx*yy],-1)
@njit(fastmath=True,cache=True)
def pixels(f,gain,m,wb,g,badge,fill,blk,tint):
    """board: flat white light + deeper ink. teacher: soft key light in the shot's own hue."""
    h,W_,_=f.shape;o=np.empty((h,W_,3),np.float32);one=np.float32(1);i=np.float32(1/255.)
    a5=np.float32(.05);p9=np.float32(.9);p75=np.float32(.75);p2=np.float32(.2);s4=np.float32(1.04)
    for y in range(h):
        for x in range(W_):
            M=m[y,x];c0,c1,c2=f[y,x,0]*i,f[y,x,1]*i,f[y,x,2]*i;r0=r1=r2=np.float32(0)
            if M<.999:
                inb=badge[0]<=x<badge[2] and badge[1]<=y<badge[3]
                for c,v in ((0,c0),(1,c1),(2,c2)):
                    b=min(one,v*gain[y,x,c])
                    if b>=p9:b=p9+(b-p9)*p75
                    b=b-p2*b*(one-b)*(one-b)
                    if inb:b=fill[y,c]
                    if c==0:r0=b
                    elif c==1:r1=b
                    else:r2=b
            if M>.001:
                w=min(one,max(np.float32(0),(c2-c0)/max(c2,a5)*4-np.float32(.4)));n0,n1,n2=one+(tint[0]-one)*w,one+(tint[1]-one)*w,one+(tint[2]-one)*w   # tint skin only
                t0,t1,t2=min(one,max(np.float32(0),(c0-blk)/(one-blk))*wb[0]*n0),min(one,max(np.float32(0),(c1-blk)/(one-blk))*wb[1]*n1),min(one,max(np.float32(0),(c2-blk)/(one-blk))*wb[2]*n2)
                l=np.float32(.114)*t0+np.float32(.587)*t1+np.float32(.299)*t2
                q=min(one,max(np.float32(0),(l-np.float32(.07))/np.float32(.28)));q=q*q*(3-2*q)
                k=min(np.float32(2.6),(l+g*l*(one-l)*q+a5*l*(one-l))/max(l,np.float32(.012)))
                t0,t1,t2=min(one,t0*k),min(one,t1*k),min(one,t2*k)
                l=np.float32(.114)*t0+np.float32(.587)*t1+np.float32(.299)*t2
                t0,t1,t2=l+(t0-l)*s4,l+(t1-l)*s4,l+(t2-l)*s4
                r0+=(t0-r0)*M;r1+=(t1-r1)*M;r2+=(t2-r2)*M
            o[y,x,0]=r0;o[y,x,1]=r1;o[y,x,2]=r2
    return o
class Grade:
    def __init__(s): s.co=None
    def light(s,f,mask,reset=False):
        """fit a smooth light map on white board pixels (linear-ish), flatten it"""
        sm=cv2.resize(f,(W//8,H//8),interpolation=cv2.INTER_AREA).astype(np.float32)
        mk=cv2.resize(mask,(W//8,H//8))
        mn,mx=sm.min(-1),sm.max(-1)
        loc=cv2.dilate(mn,np.ones((13,13)))
        ok=(mk<.1)&(mx-mn<26)&(mn>loc*.94)&(mn>95)
        if ok.sum()>300:
            A=B[ok];Yv=sm[ok]; lam=np.diag([0,1,1,4,4,4]).astype(np.float32)*len(A)*.0006
            co=np.linalg.solve(A.T@A+lam,A.T@Yv)
            s.co=co if s.co is None or reset else .9*s.co+.1*co
        L=(B@s.co).astype(np.float32) if s.co is not None else np.full(B.shape[:2]+(3,),200,np.float32)
        L=np.clip(L,110,250)
        return L
    def __call__(s,full,mask,front,reset=False):
        f=full[Y0:Y1]; mk=cv2.resize(mask,(W,1920),interpolation=cv2.INTER_LINEAR)[Y0:Y1]
        L=s.light(f,mk,reset)
        # refine mask edges against the picture
        g=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(W//3,H//3)).astype(np.float32)/255; p=cv2.resize(mk,(W//3,H//3))
        r=(9,9);mI=cv2.blur(g,r);mp_=cv2.blur(p,r);a=(cv2.blur(g*p,r)-mI*mp_)/(cv2.blur(g*g,r)-mI*mI+1e-3);b=mp_-a*mI
        m=np.clip(cv2.resize(cv2.blur(a,r)*g+cv2.blur(b,r),(W,H)),0,1); m=np.clip((m-.15)/.7,0,1)
        gain=cv2.resize((238/L).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR)
        wb=((L.mean((0,1)).mean()/L.mean((0,1)))**.5).astype(np.float32)
        b=(BADGE[0],max(0,BADGE[1]-Y0),BADGE[2],BADGE[3]-Y0) if BADGE else (0,0,0,0)
        fill=np.full((H,3),238/255.,np.float32)          # colour used to paint the question number out
        if BADGE:
            q=np.s_[max(0,b[1]):b[3],b[2]+4:b[2]+34]
            if m[q].max()<.05:
                v=np.minimum(f[q].astype(np.float32)/255*gain[q],1);v=np.where(v>=.9,.9+(v-.9)*.75,v);v=v-.2*v*(1-v)**2
                fill[q[0]]=cv2.GaussianBlur(np.median(v,1)[:,None].astype(np.float32),(1,15),5).reshape(-1,3)
        return pixels(f,gain,m.astype(np.float32),wb,np.float32(LIFT if front else .36),b,fill,np.float32(BLK),np.array(TINT,np.float32))
def sharp(u,amt=.55):
    b=cv2.GaussianBlur(u,(9,9),1.6);h,w=u.shape[:2]
    b2=cv2.resize(cv2.GaussianBlur(cv2.resize(u,(w//6,h//6),interpolation=cv2.INTER_AREA),(0,0),2),(w,h))
    return cv2.addWeighted(cv2.addWeighted(u,1.1+amt,b,-amt,0),1,b2,-.1,0)   # not clipped: to8() clips
def to8(u):return cv2.convertScaleAbs(cv2.max(u,np.zeros_like(u)),alpha=255)
