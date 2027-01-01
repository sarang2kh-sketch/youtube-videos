from render import *
from PIL import Image
def big(c,s,x,y,z,h='#ffffff',o=34):
    f=font(z,'Black'); w=f.measureText(s); c.drawString(s,x-w/2+8,y+10,f,P(INK,1,o)); c.drawString(s,x-w/2,y,f,P(INK,1,o)); c.drawString(s,x-w/2,y,f,P(h))
for n in(1,2):
    b=np.zeros((H,W,4),'u1');S=skia.Surface(b);c=S.getCanvas()
    if n==1:
        rays(c,960,620,'#ffc93c','#ffd95f',2)
        for q,x,m in(('S',290,'shock'),('J',735,'angry'),('D',1180,'calm'),('H',1625,'sweat')): pers(c,q,x,830,1.45,m,0,1.3)
        big(c,'만 원 안 낸 사람?',960,290,250,'#ffffff',44)
    else:
        rays(c,1300,560,'#ff4f3f','#ff6a58',2); pers(c,'H',1400,700,2.5,'sweat',0,1.3); big(c,'난 아무거나',560,420,210,'#ffffff',44); big(c,'괜찮아',560,660,250,'#ffe14a',44); bill(c,560,880,1.5,-6)
    a=b[:,:,:3] if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else b[:,:,2::-1]; Image.fromarray(a.copy()).resize((1280,720),Image.LANCZOS).save(f'thumb{n}.png')
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t*1000%1000)
open('film.srt','w').write('\n'.join(f"{i+1}\n{f(l['s'])} --> {f(l['s']+l['d']+.1)}\n{l['cap']}\n" for i,l in enumerate(L)))
p=None
for l in L:
    if l['ch']!=p: p=l['ch']; print('%d:%02d'%(l['s']//60,l['s']%60),p[1])
ims=[Image.open(f'thumb{n}.png').convert('RGB').resize((800,450)) for n in(1,2)];m=Image.new('RGB',(1600,450));m.paste(ims[0],(0,0));m.paste(ims[1],(800,0));m.save('tt.png')
