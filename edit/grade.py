import cv2,numpy as np,os
os.environ['GLOG_minloglevel']='3'
import mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
Y0,Y1=356,1630; W=1080;H=Y1-Y0
class Seg:
    def __init__(s):
        s.m=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='dl/selfie.tflite'),output_confidence_masks=True,output_category_mask=False)); s.p=None
    def __call__(s,bgr,reset=False):
        r=s.m.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(cv2.resize(bgr,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)))
        k=np.squeeze(r.confidence_masks[-1].numpy_view()).astype(np.float32).copy()
        if s.p is not None and not reset: k=.6*k+.4*s.p
        s.p=k
        return k   # 540x960
yy,xx=np.mgrid[0:H//8,0:W//8].astype(np.float32); yy/=H//8; xx/=W//8
B=np.stack([np.ones_like(xx),xx,yy,xx*xx,yy*yy,xx*yy],-1)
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
        x=f.astype(np.float32)
        # refine mask edges against the picture
        g=cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(W//3,H//3)).astype(np.float32)/255; p=cv2.resize(mk,(W//3,H//3))
        r=(9,9);mI=cv2.blur(g,r);mp_=cv2.blur(p,r);a=(cv2.blur(g*p,r)-mI*mp_)/(cv2.blur(g*g,r)-mI*mI+1e-3);b=mp_-a*mI
        m=np.clip(cv2.resize(cv2.blur(a,r)*g+cv2.blur(b,r),(W,H)),0,1); m=np.clip((m-.15)/.7,0,1)
        gain=cv2.resize(238/L,(W,H),interpolation=cv2.INTER_CUBIC)
        bd=np.clip(x*gain,0,255)/255
        bd=np.where(bd<.9,bd,.9+(bd-.9)*.75)
        bd=np.clip(bd-.10*bd*(1-bd)*2*(1-bd),0,1)          # deeper ink
        # teacher: soft key light (exposure + shadow lift), same hue as shot, neutral WB from the board
        wb=(L.mean((0,1)).mean()/L.mean((0,1)))**.5
        t=np.clip(x/255*wb,0,1); lum=t@np.array([.114,.587,.299],np.float32)
        ss=np.clip((lum-.07)/.28,0,1); ss=ss*ss*(3-2*ss)
        nl=lum+(.52 if front else .36)*lum*(1-lum)*ss+.05*lum*(1-lum)
        k=(nl/np.maximum(lum,.012))[...,None]
        t=np.clip(t*np.minimum(k,2.6),0,1); g2=(t@np.array([.114,.587,.299],np.float32))[...,None]; t=np.clip(g2+(t-g2)*1.04,0,1)
        return bd,t,m
def sharp(u,amt=.55):
    b=cv2.GaussianBlur(u,(0,0),1.6); b2=cv2.GaussianBlur(u,(0,0),12)
    return np.clip(u+(u-b)*amt+(u-b2)*.10,0,1)
def comp(bd,t,m,stage):
    """stage 1 = dark studio look behind the teacher, 0 = clean board"""
    if stage>0:
        d=cv2.resize(cv2.GaussianBlur(cv2.resize(bd,(W//4,H//4)),(0,0),2.2),(W,H)); 
        Yv,Xv=np.mgrid[0:H,0:W].astype(np.float32); v=np.exp(-(((Xv-540)/620)**2+((Yv-480)/620)**2))[...,None]
        dk=d*(.10+.30*v)*np.array([1.12,1.0,.86],np.float32)
        bd=bd*(1-stage)+dk*stage
    return bd*(1-m[...,None])+t*m[...,None]
if __name__=='__main__':
    seg=Seg();r=[]
    for ts in [6,14,45,110,158,177]:
        c=cv2.VideoCapture('src.mov');c.set(cv2.CAP_PROP_POS_MSEC,ts*1000);ok,f=c.read()
        if f.shape[0]<f.shape[1]: f=cv2.rotate(f,cv2.ROTATE_90_CLOCKWISE)
        mk=seg(f,True);fr=ts in(6,14,177);bd,t,m=Grade()(f,mk,fr,True)
        a=sharp(comp(bd,t,m,0));l=[f[Y0:Y1],(a*255).astype(np.uint8)]
        l.append((sharp(comp(bd,t,m,1))*255).astype(np.uint8) if fr else (np.dstack([m]*3)*255).astype(np.uint8)); r.append(np.vstack([cv2.resize(q,(540,637),interpolation=cv2.INTER_AREA) for q in l]))
    cv2.imwrite('g.jpg',np.hstack(r))
