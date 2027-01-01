import sys,subprocess,json,numpy as np,cv2
from grade import *; from cam import cam
P=json.load(open('plan.json'));k,n=int(sys.argv[1]),int(sys.argv[2]);cv2.setNumThreads(1)
fr=[min(181.8,a+(j+.25)*.05) for a,b,f,c in P['edl'] for j in range(c)]
lo,hi=len(fr)*k//n,len(fr)*(k+1)//n
pre=max(0,fr[lo]-.5)
d=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{pre:.3f}','-i','src.mov','-vf','fps=30,hqdn3d=1.6:1.2:4:4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
o=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709','-c:v','libx264','-threads','1','-preset','ultrafast','-crf','10','-pix_fmt','yuv420p',f'v{k}.mp4'],stdin=subprocess.PIPE)
seg=Seg();G=Grade();idx=-1;last=-9;f=None
for i in range(lo,hi):
    want=int(round((fr[i]-pre)*30))
    while idx<want:
        b=d.stdout.read(1080*1920*3)
        if len(b)<1080*1920*3: break
        f=np.frombuffer(b,np.uint8).reshape(1920,1080,3);idx+=1
    jump=abs(fr[i]-last)>.2;last=fr[i]
    front=fr[i]<17.9 or fr[i]>174.3
    bd,t,mm=G(f,seg(f,jump),front,jump)
    x=comp(bd,t,mm,0).astype(np.float32);z,tx,ty=cam(i/30)
    x=cv2.warpAffine(x,np.float32([[z,0,tx],[0,z,ty]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    o.stdin.write((sharp(x)*255+.5).astype(np.uint8).tobytes())
    if (i-lo)%100==0: print(k,i-lo,hi-lo,flush=True)
o.stdin.close();o.wait();d.kill();print('DONE',k)
