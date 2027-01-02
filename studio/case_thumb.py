from case import *
from PIL import Image
b=np.zeros((H,W,4),'u1');S=skia.Surface(b);c=S.getCanvas()
sky(c,1.3); c.save();c.translate(-300,300);c.scale(1.12,1.12);nose(c,1.35,1,1);c.restore()
c.drawCircle(790,430,285,P('#ff2d20',1,26))
out(c,'기장이',1500,280,220,'#ffffff',46,760); out(c,'왜 밖에?!',1490,550,230,'#ffe14a',50,780); chick(c,1660,860,.72,1,0,'shock',6)
a=b[:,:,:3] if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else b[:,:,2::-1]; Image.fromarray(a.copy()).resize((1280,720),Image.LANCZOS).save('thumb.png')
