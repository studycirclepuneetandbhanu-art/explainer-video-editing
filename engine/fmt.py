"""Output format. FMT=45: 1080x1350 (4:5 feed post). FMT=IG: 1080x1920 with a centred tagline touching the picture, no logo,
no progress bar, and the areas Instagram covers (top bar, channel name at the bottom) left black. Default: 1080x1920 (9:16)."""
import os,spec
F45=os.environ.get('FMT')=='45';IG=os.environ.get('FMT')=='IG'
HD,V,FH,S,LOW=(142,1008,1350,.8,142+1008-122) if F45 else (420,1150,1920,1,420+1150-120) if IG else (190,spec.H,1920,1,spec.H+190-205)   # header, picture height, frame height, card scale, low-card centre
LST,LBIG=(HD+V-62,HD+V-106) if F45 else (HD+V-90,HD+V-165) if IG else (LOW,LOW-10)      # stickers and hook sit below the face
TOP=HD+(80 if F45 else 102)
SHOTS=spec.SHOTS45 if F45 else spec.SHOTSIG if IG else spec.SHOTS
