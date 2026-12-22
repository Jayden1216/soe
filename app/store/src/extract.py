# compose.py가 쓰는 그림을 index.html에서 꺼내 art/에 만든다: 원본(이름.png), 여백을 잘라낸 검(c_이름.png), 밝은 로고(logo_w.png)
import re,io,os,base64
import cv2,numpy as np
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));O=os.path.join(H,'art');os.makedirs(O,exist_ok=True)
s=open(os.path.join(H,'../../../index.html'),encoding='utf8').read()
for k,d in re.findall(r'"?([A-Za-z_0-9]+)"?: ?"data:image/\w+;base64,([^"]+)"',s):
  im=Image.open(io.BytesIO(base64.b64decode(d))).convert('RGBA');im.save(f'{O}/{k}.png')
  if re.fullmatch(r'sw\d|w_\w+',k):
    a=np.array(im);n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>60).astype('uint8'));m=1+st[1:,4].argmax()
    a[cv2.dilate((l==m).astype('uint8'),np.ones((25,25)))==0]=0;o=Image.fromarray(a);o.crop(o.getbbox()).save(f'{O}/c_{k}.png')
  if k=='logo':
    l=np.array(im).astype(int);r,g,b=l[...,0],l[...,1],l[...,2];dk=(r-np.maximum(g,b))<=45;L=(r+g+b)/3;w=l.copy()
    w[dk]=np.stack([236+0*L,228+0*L,210+0*L,l[...,3]*np.clip(1.25-L/200,0,1)],-1)[dk];Image.fromarray(w.clip(0,255).astype('uint8')).save(f'{O}/logo_w.png')
print('ok')
