# 채널 배너 2560x1440. 글자는 모든 기기에서 보이는 가운데 1546x423 안에 둔다. L.json이 있는 작업 폴더에서 실행
from case import *
from PIL import Image
b=np.zeros((1440,2560,4),'u1');S=skia.Surface(b);c=S.getCanvas()
rays(c,1280,720,'#ffc93c','#ffd95f',.06); c.save();c.scale(1.34,1.34);c.restore()
tiny(c,300,420,.62,1.2,1,-6)
c.save();c.translate(2270,760);c.rotate(7);rr(c,-170,-230,340,460,20,P('#8f9bb5'));rr(c,-142,-196,284,392,10,P('#fff3d6'));c.save();c.clipRect(skia.Rect.MakeXYWH(-142,-196,284,392));man(c,'A',0,60,.85,'shock',0,1.3);c.restore();c.drawPath(path(('moveTo',0,-230),('cubicTo',40,-300,-40,-340,20,-420)),P('#5b6682',1,14));c.restore()
bolt(c,250,930,50,250,rot=-24)
chick(c,735,722,.7,1.0,0,'calm',-3); out(c,'치킨 수사대',1390,735,200,'#ffffff',36); out(c,'믿기 힘든 실화, 진짜 범인을 찾는다',1390,856,60,'#ffe14a',20)
a=b[:,:,:3] if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else b[:,:,2::-1]; Image.fromarray(a.copy()).save('banner.png')
