"""Output format. FMT=45 gives 1080x1350 (4:5 feed post); default is 1080x1920 (9:16)."""
import os,spec
F45=os.environ.get('FMT')=='45'
HD,V,FH,S,LOW=(142,1008,1350,.8,142+1008-122) if F45 else (190,spec.H,1920,1,spec.H+190-205)   # header, picture height, frame height, card scale, low-card centre
LST,LBIG=(HD+V-62,HD+V-106) if F45 else (LOW,LOW-10)      # stickers and hook sit below the face
TOP=HD+(80 if F45 else 102)
SHOTS=spec.SHOTS45 if F45 else spec.SHOTS
