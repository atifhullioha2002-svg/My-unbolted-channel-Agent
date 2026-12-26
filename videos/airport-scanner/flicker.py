# flicker: a place that goes up and down on every other frame for 6+ frames in a row (moving things do not do that)
"""python3 flicker.py NAME FILE.mp4 : places that go light and dark on every other frame"""
import sys,cv2,numpy as np
p=sys.argv[1]; c=cv2.VideoCapture(sys.argv[2] if len(sys.argv)>2 else f'parts/{p}.mp4'); L=[]
while 1:
    ok,f=c.read()
    if not ok: break
    L.append(cv2.resize(cv2.blur(f,(24,24)),(80,45),interpolation=3).astype('f4').mean(2))
L=np.array(L); d=np.diff(L,axis=0); n=len(d); run=np.zeros(L.shape[1:],int); out=[]; W=5
for i in range(W-1,n):
    s=d[i-W+1:i+1]; alt=(np.sign(s[1:])==-np.sign(s[:-1])).all(0)&(np.abs(s).min(0)>2.5)
    if alt.sum()>=2: k=np.unravel_index((alt*np.abs(s).min(0)).argmax(),alt.shape); out.append((i-W+1,round(float(np.abs(s).min(0)[k]),1),int(alt.sum()),int(k[1]*24),int(k[0]*24)))
print(p,'flicker windows',len(out),out[:8])
