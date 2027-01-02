# "숨은 이유" 쇼츠 렌더러(1080x1920, 30fps, 인물 없이 단면 그림). 사용: why.py still a.png 줄:0.8 ... | why.py part k n
import re,sys
from r1x import *
W,H,FPS=1080,1920,30
T1,T2=[x.replace('_',' ') for x in L[0]['a']['title'].split('/')]
R=np.random.RandomState(7)
def grad(pts,cs,a=1,st=0):
    p=skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear(pts,[col(c,a) for c in cs])); 
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeCap(skia.Paint.kRound_Cap)
    return p
def out(c,s,x,y,z,h='#ffffff',o=24,mw=940):
    z=min(z,z*mw/max(1,font(z,'Black').measureText(s))); f=font(z,'Black'); w=f.measureText(s)
    if o: c.drawString(s,x-w/2,y,f,P('#0b0f1c',1,o))
    c.drawString(s,x-w/2,y,f,P(h))
def bg(c,t,hot=0):
    a,b,d=(('#2c4a86','#16264d','#0a1228'),('#a34522','#54200f','#1f0b06'))[hot]
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1150,[col(a),col(b),col(d)],[0,.55,1])))
    for i in range(22): c.drawCircle((i*197+t*(8+i%5*4))%1180-50,(i*331-t*(14+i%3*8))%1920,2+i%4*1.6,P('#ffffff',.13))
    c.drawOval(skia.Rect.MakeXYWH(180,1262,720,90),skia.Paint(AntiAlias=True,Color=col('#000000',.45),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,26)))
# 컵: 원점은 가운데, y -320(위)~320(아래), 반너비 위 270 / 아래 190
hw=lambda y:270-80*(y+320)/640
def trap(y0,y1,d=0): return path(('moveTo',-hw(y0)+d,y0),('lineTo',hw(y0)-d,y0),('lineTo',hw(y1)-d,y1),('lineTo',-hw(y1)+d,y1),('close',))
def rec(f):
    r=skia.PictureRecorder(); f(r.beginRecording(skia.Rect.MakeXYWH(-400,-500,800,1000))); return r.finishRecordingAsPicture()
NY0,NY1=-215,130
def _noodle(c):
    c.save(); c.clipPath(trap(NY0,NY1,24),True); c.drawPaint(P('#c98a2c'))
    n=0
    for d in range(3):
        for k in range(62):
            y=NY0-10+(k+R.rand())*(NY1-NY0+20)/62
            if R.rand()<(y-NY0)/(NY1-NY0)*.35: continue       # 위는 촘촘, 아래는 성글게
            x=-300+R.rand()*40; am=9+R.rand()*13; wl=34+R.rand()*22; ph=R.rand()*6.28; ti=(R.rand()-.5)*.14
            p=skia.Path(); xs=np.arange(x,320,6); ys=y+am*np.sin(xs/wl*3.14+ph)+ti*xs; p.moveTo(float(xs[0]),float(ys[0])); [p.lineTo(float(a),float(b)) for a,b in zip(xs[1:],ys[1:])]
            c.drawPath(p,P('#8a5616',.55,15)); c.drawPath(p,P(('#e0a13a','#efb850','#f8cd70')[d],1,11)); c.drawPath(p,P('#ffe9ad',.55,3))
    c.restore()
    for i in range(16):
        x=-190+i*25+R.randint(-6,6); y=NY0-12+R.randint(-10,8); k=i%4
        if k==0: rr(c,x-20,y-16,40,30,12,P('#ffd94a')); rr(c,x-12,y-12,18,9,5,P('#fff0a0'))
        elif k==1: c.drawCircle(x,y,14,P('#57b548')); c.drawCircle(x,y,7,P('#d8f5b8'))
        elif k==2: rr(c,x-17,y-13,34,26,6,P('#a5563a')); rr(c,x-12,y-9,14,7,3,P('#cf8262'))
        else: c.drawPath(path(('moveTo',x-16,y+8),('quadTo',x,y-24,x+17,y+8)),P('#ff8b6b',1,12))
NOOD=rec(_noodle)
def strand(c,a=1): c.drawPicture(NOOD)
def shell(c,cutx=None):           # 겉모습
    c.save()
    if cutx is not None: c.clipRect(skia.Rect.MakeXYWH(cutx,-420,900,900))
    c.drawPath(trap(-320,320),grad([(-270,0),(270,0)],['#c9ced8','#ffffff','#f1f3f7','#b4bac8'])); c.save(); c.clipPath(trap(-320,320),True)
    c.drawRect(skia.Rect.MakeXYWH(-300,-190,600,330),grad([(-270,0),(270,0)],['#a81d16','#f2493a','#e23a2c','#8f1510'])); c.drawRect(skia.Rect.MakeXYWH(-300,-206,600,12),P('#f6bd3b')); c.drawRect(skia.Rect.MakeXYWH(-300,144,600,12),P('#f6bd3b'))
    text(c,'컵라면',0,20,150,'#ffffff','Black'); c.restore()
    c.drawOval(skia.Rect.MakeXYWH(-284,-360,568,84),grad([(-280,0),(280,0)],['#d5dae4','#ffffff','#c4cad6'])); c.drawOval(skia.Rect.MakeXYWH(-262,-352,524,64),grad([(-260,0),(260,0)],['#f3c64a','#ffe08a','#e6ac2c'])); c.restore()
def cutaway(c,t,water=0,nood=1,hot=0,loose=0,lid=0):
    c.drawPath(trap(-320,320),P('#eef1f7')); c.drawPath(trap(-320,296,24),grad([(0,-320),(0,300)],['#28324e','#3b4868']))
    if water>0:
        y=296-water*560; c.save();c.clipPath(trap(-320,296,24),True)
        p=skia.Path();p.moveTo(-300,300);[p.lineTo(x,y+6*math.sin(x*.03+t*6)) for x in range(-300,301,20)];p.lineTo(300,300);p.close();c.drawPath(p,grad([(0,y),(0,300)],['#ffb45e','#e0702a'],.92)); c.restore()
    if nood: c.save();c.translate(3*math.sin(t*2)*loose,4*math.sin(t*2.6)*loose);strand(c);c.restore()
    if water>0:
        c.save();c.clipPath(trap(-320,296,24),True);p.offset(0,0);c.drawPath(p,P('#ff9a3c',.26))
        for i in range(26):
            u=(t*.45+i*.618)%1;x=-210+(i*83)%420;yy=290-u*560*water; c.drawCircle(x+8*math.sin(t*3+i),yy,4+i%4*2,P('#fff1cf',.75*(1-u*.6),3))
        c.restore()
    c.drawPath(path(('moveTo',-hw(-320),-320),('lineTo',-hw(320),320),('lineTo',hw(320),320),('lineTo',hw(-320),-320)),P('#8d96ab',.9,5)); rr(c,-292,-340,584,30,15,grad([(-290,0),(290,0)],['#d5dae4','#ffffff','#b9c0ce']))
def steam(c,x,y,t,n=4):
    for i in range(n):
        u=(t*.4+i/n)%1;X=x+(i-(n-1)/2)*95; c.drawPath(path(('moveTo',X,y-170*u),('cubicTo',X+46,y-60-170*u,X-46,y-120-170*u,X+10,y-190-170*u)),skia.Paint(AntiAlias=True,Color=col('#ffffff',.5*math.sin(3.14*u)),Style=skia.Paint.kStroke_Style,StrokeWidth=26,StrokeCap=skia.Paint.kRound_Cap,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,11)))
def arrow(c,pts,h,w=18,a=1):
    c.drawPath(path(('moveTo',*pts[0]),('cubicTo',*pts[1],*pts[2],*pts[3])),P(h,a,w)); (x2,y2),(x1,y1)=pts[3],pts[2]; q=math.atan2(y2-y1,x2-x1); c.drawPath(path(('moveTo',x2+math.cos(q)*w*2,y2+math.sin(q)*w*2),('lineTo',x2+math.cos(q+2.1)*w*1.9,y2+math.sin(q+2.1)*w*1.9),('lineTo',x2+math.cos(q-2.1)*w*1.9,y2+math.sin(q-2.1)*w*1.9),('close',)),P(h,a))
def stamp(c,s,x,y,z,h,lt,rot=-6):
    if lt<0: return
    g=back(lt/.22); c.save();c.translate(x,y);c.rotate(rot);c.scale(1.5-.5*g,1.5-.5*g);out(c,s,0,0,z,h,30);c.restore()
def frame(c,t,l):
    lt=t-l['s'];s,a=l['sc'],l['a'];D=l['d'];u=min(1,lt/D); bg(c,t,1 if s in('pour','mix') else 0)
    c.save(); z=1+.045*u; c.translate(540,980);c.scale(z,z)
    if s=='cut':      # 자르기 → 단면
        k=ez((lt-.25)/.55); c.save();c.rotate(1.2*math.sin(t*1.5)); cutaway(c,t); x=-330+700*k
        if k<1: shell(c,x)
        if 0<k<1: c.drawLine(x,-430,x-20,400,P('#ffffff',.95,9)); c.drawLine(x,-430,x-20,400,P('#9fd4ff',.4,34))
        c.restore()
    elif s=='gap':
        k=ez(lt/.5); c.translate(0,-50*k); c.scale(1+.3*k,1+.3*k); cutaway(c,t); q=.5+.5*math.sin(t*9); c.drawPath(trap(146,290,34),P('#ff4f3f',.20+.25*q)); c.drawPath(trap(146,290,34),P('#ff6a58',1,7)); 
        if lt>.3: out(c,'텅!' if 'q' not in a else '꼼수?',0,250,86 if 'q' not in a else 84,'#ffe14a',20)
    elif s=='float':
        cutaway(c,t,nood=0); c.save();c.translate(0,9*math.sin(t*4));strand(c);c.restore(); [arrow(c,[(x,282),(x,250),(x,220),(x,182)],'#6fe3a8',13) for x in(-110,0,110)]; stamp(c,'일부러!',0,-392,138,'#6fe3a8',lt-D*.35)
    elif s=='pour':
        w=ez((lt-.2)/(D*.95)); c.save(); 
        if u<.9: rr(c,-196,-760,34,760+296-w*300,17,grad([(-196,0),(-162,0)],['#ffd9a0','#ffb45e','#ffd9a0'],.95))
        cutaway(c,t,water=w); u<.9 and rr(c,-196,-330,26,600-w*380,13,P('#ffd9a0',.8)); c.restore(); 
        if u>.35: arrow(c,[(360,-120),(420,40),(400,200),(250,232)],'#ffe14a',16)
        steam(c,0,-340,t)
    elif s=='mix':
        cutaway(c,t,water=1,loose=1.6); steam(c,0,-340,t)
        o=.55+.45*math.sin(t*6)
        for q in(-1,1): arrow(c,[(q*60,270),(q*60,160),(q*60,60),(q*60,-20)],'#ff4f3f',17,.6+.4*o); arrow(c,[(q*165,-225),(q*175,-150),(q*170,-60),(q*160,10)],'#ffe14a',17,.6+.4*o)
        out(c,'위에서도',0,-385,92,'#ffe14a'); u>.4 and out(c,'아래에서도',0,402,84,'#ff8a78')
    elif s=='wall':
        cutaway(c,t); g=.5+.5*math.sin(t*8); c.drawPath(path(('moveTo',-hw(NY0)+24,NY0),('lineTo',-hw(NY1)+24,NY1)),P('#6fe3a8',.5+.5*g,16)); c.drawPath(path(('moveTo',hw(NY0)-24,NY0),('lineTo',hw(NY1)-24,NY1)),P('#6fe3a8',.5+.5*g,16))
        [arrow(c,[(q*60,y),(q*90,y),(q*120,y),(q*160,y)],'#6fe3a8',15) for q in(-1,1) for y in(-130,-30,70)]; u>.45 and stamp(c,'꽉!',0,-392,138,'#6fe3a8',lt-D*.45)
    elif s=='press':
        k=ez((lt-.35)/.8)
        for q,n in((-1,0),(1,1)):
            sq=k*(.34 if not n else .035); c.save();c.translate(q*255,50);c.scale(.74,.74);c.translate(0,320);c.rotate(-5*k if not n else 0);c.scale(1+sq*.3,1-sq);c.translate(0,-320)
            cutaway(c,t,nood=n); (not n and k>.3) and [c.drawPath(path(('moveTo',-hw(y)*.8,y),('lineTo',-60,y+34),('lineTo',40,y-26),('lineTo',hw(y)*.8,y+14)),P('#ffffff',.55*k,9)) for y in(-170,-20,130)]; c.restore(); top=50-320*.74-18+640*.74*sq; y=min(top,-760+ (lt/.35)*(760+top)) if lt<.35 else top
            rr(c,q*255-225,y-96,450,90,16,grad([(0,y-96),(0,y)],['#8f9bb5','#5b6682'])); out(c,'면 없음' if not n else '면 있음',q*255,372,72,'#ff8a78' if not n else '#6fe3a8')
        text(c,'이해를 돕기 위한 그림입니다',0,-420,38,'#ffffff','Medium',a=.7)
    elif s=='tilt':
        c.save();cutaway(c,t,nood=0); k=min(1,lt/(D*.45)); y=-560+(1-(1-k)**2)*0+560*k*k; r=0 if k<1 else -24*back((lt-D*.45)/.3); c.translate(0,y+(70 if k>=1 else 0)*ez((lt-D*.45)/.3)); c.rotate(r); c.save();c.scale(.72,.72);strand(c);c.restore(); c.restore(); stamp(c,'또 실패!',0,-392,138,'#ff6a58',lt-D*.62)
    elif s=='turn':   # 거꾸로
        k=ez((lt-.1)/.6); c.save();c.rotate(180*k);shell(c);c.restore(); stamp(c,'거꾸로!',0,-392,138,'#ffe14a',lt-.45)
    elif s=='cover':  # 면 위에 컵 씌우고 뒤집기
        k=ez(lt/(D*.42)); f=ez((lt-D*.58)/(D*.3)); c.save();c.rotate(-180+180*f)
        c.save();strand(c);c.restore(); c.save(); c.translate(0,760*(1-k)); c.saveLayer(None,None); cutaway(c,t,nood=0); c.restore(); c.restore(); k>.02 and strand(c)
        c.restore(); f>.95 and stamp(c,'성공!',0,-392,138,'#6fe3a8',lt-D*.88)
    elif s=='year':
        for i in range(-2,3): c.save();c.translate(i*430-((t*150)%430)+0,150);c.scale(.62,.62);shell(c);c.restore()
        rr(c,-540,350,1080,40,0,grad([(0,350),(0,390)],['#8f9bb5','#4b5570'])); stamp(c,a['t'],0,-250,230,'#ffe14a',lt-.05,-4)
    elif s=='end': c.save();c.rotate(1.2*math.sin(t*1.5));shell(c);c.restore(); steam(c,0,-380,t); text(c,'※ 제품마다 구조가 다를 수 있어요',0,400,38,'#ffffff','Medium',a=.8)
    c.restore()
    if lt<.06 and l['i']: c.drawPaint(P('#ffffff',.35))
    out(c,T1,540,270,88,'#ffffff',22,860); out(c,T2,540,372,104,'#ffe14a',24,860)
    if lt<D+.25:
        ps=re.split(r'(?<=[.?!,])\s+',l['cap']); ph=[]
        for p in ps:
            if ph and len(ph[-1])+len(p)<13: ph[-1]+=' '+p
            else: ph.append(p)
        T=sum(map(len,ph));cum=0;cur=ph[-1]
        for p in ph:
            cum+=len(p)
            if u<cum/T: cur=p;break
        f=font(82,'Black'); ls=wrap(cur,f,840); b=wrap(cur,f,f.measureText(cur)*.6); ls=b if len(ls)==2==len(b) else ls
        for i,x in enumerate(ls): out(c,x,540,1490+i*98,82,'#ffffff',26,880)
def draw(c,t):
    i=max([j for j,l in enumerate(L) if l['s']<=t] or [0]);l=L[i];frame(c,max(t,l['s']),l)
if __name__=='__main__':
    buf=np.zeros((H,W,4),'u1');S=skia.Surface(buf); rgba=skia.kN32_ColorType==skia.kRGBA_8888_ColorType
    if sys.argv[1]=='still':
        from PIL import Image
        xs=sys.argv[3:]; n6=min(7,len(xs)); m=Image.new('RGB',(n6*288,512*math.ceil(len(xs)/7)))
        for n,x in enumerate(xs):
            i,u=map(float,x.split(':'));l=L[int(i)];draw(S.getCanvas(),l['s']+u*(l['e']-l['s']));im=Image.fromarray(buf[:,:,:3].copy() if rgba else buf[:,:,2::-1].copy())
            if len(xs)==1: m=im
            else: m.paste(im.resize((288,512)),(n%7*288,n//7*512))
        m.save(sys.argv[2])
    else:
        k,N=int(sys.argv[2]),int(sys.argv[3]);T=int(END*FPS);a,b=T*k//N,T*(k+1)//N
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba' if rgba else 'bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-g','60',f'p{k}.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b): draw(S.getCanvas(),f/FPS);p.stdin.write(buf.tobytes())
        p.stdin.close();p.wait()
