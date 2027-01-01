from render import *
from PIL import Image
def mascot(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    body=path(('moveTo',0,-190),('cubicTo',190,-190,190,60,60,140),('lineTo',-60,140),('cubicTo',-190,60,-190,-190,0,-190),('close',))
    for st in(1,0):
        p=(lambda h:P(INK,1,30) if st else P(h)); rr(c,-26,110,52,150,26,p('#fff8ea'));c.drawCircle(-26,262,36,p('#fff8ea'));c.drawCircle(26,262,36,p('#fff8ea'));c.drawPath(body,p('#e28a34'))
    c.save();c.clipPath(body,True);c.drawCircle(150,40,120,P('#c56d20'));c.drawCircle(-95,-95,26,P('#ffc277'));[c.drawCircle(a,b,r,P('#ffb25a')) for a,b,r in((-120,-30,10),(-20,105,11),(36,92,8))];c.restore()
    for e in(-1,1): c.drawCircle(e*52-4,-34,34,P('#ffffff'));c.drawCircle(e*52+6,-30,19,P(INK));c.drawCircle(e*52+12,-38,7,P('#ffffff'));c.drawCircle(e*98-4,20,20,P('#ff7f6a',.55))
    c.drawPath(path(('moveTo',-92,-88),('lineTo',-26,-72)),P(INK,1,13));c.drawPath(path(('moveTo',24,-76),('quadTo',60,-104,92,-84)),P(INK,1,13));c.drawPath(path(('moveTo',-22,32),('quadTo',6,58,38,26)),P(INK,1,12))
    hat=path(('moveTo',-128,-122),('cubicTo',-130,-270,-70,-292,0,-268),('cubicTo',70,-292,130,-270,128,-122),('close',))
    c.drawPath(hat,P(INK,1,30));brim=skia.Rect.MakeXYWH(-205,-158,410,64);c.drawOval(brim,P(INK,1,30));c.drawPath(hat,P('#3d6bff'));c.drawRect(skia.Rect.MakeXYWH(-129,-172,258,38),P('#ffe14a'));c.drawOval(brim,P('#3156d6'))
    c.drawLine(182,128,232,222,P(INK,1,50));c.drawLine(182,128,232,222,P('#ff4f3f',1,26));c.drawCircle(146,58,76,P(INK));c.drawCircle(146,58,60,P('#ffffff'));c.drawCircle(146,58,46,P('#bfeaff'));c.drawArc(skia.Rect.MakeXYWH(114,26,64,64),190,70,False,P('#ffffff',1,10));c.restore()
def big(c,s,x,y,z,h='#ffffff',o=34):
    f=font(z,'Black');w=f.measureText(s);c.drawString(s,x-w/2+6,y+8,f,P(INK,1,o));c.drawString(s,x-w/2,y,f,P(INK,1,o));c.drawString(s,x-w/2,y,f,P(h))
def out(w,h,fn,name):
    b=np.zeros((h,w,4),'u1');S=skia.Surface(b);fn(S.getCanvas());a=b[:,:,:3] if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else b[:,:,2::-1];Image.fromarray(a.copy()).save(name)
D='/home/user/longform/채널_프로필/'
def prof(c): rays(c,400,420,'#ffc93c','#ffd95f',.06);mascot(c,380,412,1.0,-5)
def ban(c):
    rays(c,1280,720,'#ffc93c','#ffd95f',.06)
    for q,x,m in(('S',95,'happy'),('J',355,'smirk'),('D',2205,'calm'),('H',2465,'sweat')): pers(c,q,x,850,.92,m,0,1.3)
    c.drawRect(skia.Rect.MakeXYWH(0,1000,2560,440),P('#b9713a'));c.drawRect(skia.Rect.MakeXYWH(0,1000,2560,26),P('#d98b4c'))
    mascot(c,735,722,.7,-5);big(c,'치킨 수사대',1390,735,200,'#ffffff',36);big(c,'웃다 보면 사람 마음이 보인다',1390,856,62,'#ffe14a',20)
out(800,800,prof,D+'프로필사진.png');out(2560,1440,ban,D+'배너.png')
a=Image.open(D+'배너.png').resize((1280,720));p=Image.open(D+'프로필사진.png');m=Image.new('RGB',(1900,720),'white');m.paste(a,(0,0));m.paste(p.resize((560,560)),(1310,0));m.paste(p.resize((98,98)),(1310,590))
from PIL import ImageDraw;ImageDraw.Draw(m).rectangle([(2560-1546)/4,(1440-423)/4,(2560+1546)/4,(1440+423)/4],outline='red',width=2);m.save('brand.png')
