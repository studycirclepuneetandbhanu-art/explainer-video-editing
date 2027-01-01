"""preview.py OUT.jpg COLS t1 t2 ... (source seconds): graded frame + graphics, for checking a design quickly."""
import sys,os,subprocess;sys.path.insert(0,os.getcwd())
from grade import *
from cam import cam
from fmt import V,HD,FH
from plan import m,spec,out,SP,LAST
PV=os.environ.get('PV','preview')
ts=[float(x) for x in sys.argv[3:]];E=ENG
fr=[min(int(m(t)*30),out[-1][2]+out[-1][3]-1) for t in ts]
subprocess.run(['rm','-rf',PV]);subprocess.run(['node',E+'/shot.js',PV,'list',*map(str,sorted(set(fr)))],check=True,stdout=-3)
s=Seg();o=[]
for t,i in zip(ts,fr):
    t=next(min(LAST,a+(i-f)*SP/30) for a,b,f,n in out if f<=i<f+n)
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.3f}','-i','src.mov','-frames:v','1','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=-1).stdout
    f=np.frombuffer(b,np.uint8).reshape(1920,1080,3);x=Grade()(f,s(f,True),any(a<=t<=b for a,b in spec.FRONT),True)
    z,tx,ty=cam(i/30);x=cv2.warpAffine(x,np.float32([[z,0,tx],[0,z,ty]]),(W,V));bg=np.zeros((FH,1080,3),np.float32);bg[HD:HD+V]=to8(sharp(x))
    p=cv2.imread(f'{PV}/{i:05d}.png',-1).astype(np.float32);a=p[...,3:]/255
    o.append(cv2.resize((bg*(1-a)+p[...,:3]*a).astype(np.uint8),(360,FH//3),interpolation=cv2.INTER_AREA))
c=int(sys.argv[2])
while len(o)%c:o.append(o[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[k:k+c]) for k in range(0,len(o),c)]))
