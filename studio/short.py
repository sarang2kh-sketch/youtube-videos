# 세로 쇼츠(1080x1920, 30fps) 렌더러. 사용: short.py still a.png 줄:0.8 ... | short.py part k n
# 장면: table(m=S:happy,... age=0~3 plate=1/0) face(mood, in=1 속마음, pop, age, eat=1) big(t,c) case(age)
import render as R
from render import *
W,H,FPS=1080,1920,30
C['B']=dict(n='사장님',m='',c='#ff8a70',h='#4a3a34',k='#f3c7a0')
TITLE=('37년째 아무도','못 먹은 만두'); HAIR={k:C[k]['h'] for k in C}
def rays(c,x,y,a,b,t):
    c.drawPaint(P(a))
    for i in range(12):
        q=i*math.pi/6+t*.35; c.drawPath(path(('moveTo',x,y),('lineTo',x+2600*math.cos(q),y+2600*math.sin(q)),('lineTo',x+2600*math.cos(q+.26),y+2600*math.sin(q+.26)),('close',)),P(b))
def mandu(c,x,y,s,t=0,steam=1,eyes=0):
    c.save();c.translate(x,y);c.scale(s,s)
    if steam:
        for i in (-1,0,1):
            u=(t*.6+i*.33)%1; c.drawPath(path(('moveTo',i*50,-90-90*u),('cubicTo',i*50+30,-120-90*u,i*50-30,-150-90*u,i*50,-180-90*u)),P('#ffffff',.75*(1-u),12))
    b=path(('moveTo',-130,50),('cubicTo',-150,-60,-70,-100,0,-100),('cubicTo',70,-100,150,-60,130,50),('cubicTo',80,78,-80,78,-130,50),('close',))
    c.drawPath(b,P('#fff4dc')); c.drawPath(b,P(INK,1,9))
    for i in range(-3,4): c.drawLine(i*13,-84+abs(i)*3,i*30,-30+abs(i)*6,P('#d9b98a',1,7))
    c.restore()
def old(c,k,x,y,s,age):
    if age<1: return
    c.save();c.translate(x,y+math.sin(R_T*1.9+ord(k))*3*s);c.scale(s,s); g={1:'#4a3a34',2:'#8d8a88',3:'#f2f2f2'}[age]
    if k in 'JD':
        if age==1: [c.drawLine(a,-34+abs(a)*-.2,a,-26+abs(a)*-.2,P(g,1,4)) for a in range(-48,49,12)]
        else: c.drawPath(path(('moveTo',-60,-62),('cubicTo',-70,20,-24,70 if age==3 else 20,0,120 if age==3 else 40),('cubicTo',24,70 if age==3 else 20,70,20,60,-62),('cubicTo',30,-28,-30,-28,-60,-62),('close',)),P(g))
    if age>1:
        for j in range(age): c.drawLine(-34,-176+j*13,34,-176+j*13,P('#b98460',1,4))
        for q in (-1,1): c.drawLine(q*72,-108,q*88,-114,P('#b98460',1,4)); c.drawLine(q*72,-100,q*88,-98,P('#b98460',1,4))
    c.restore()
R_T=0
def who(c,k,x,y,s,mood,talk,t,look,age):
    global R_T; R_T=t
    if k!='B': C[k]['h']={0:HAIR[k],1:HAIR[k],2:'#8d8a88',3:'#f2f2f2'}[age]
    pers(c,k,x,y,s,mood,talk,t,look); old(c,k,x,y,s,age)
    if k=='B':
        c.save();c.translate(x,y+math.sin(t*1.9+ord(k))*3*s);c.scale(s,s); rr(c,-100,-246,200,62,24,P('#ffffff')); rr(c,-104,-200,208,26,10,P('#ff4f3f')); c.drawPath(path(('moveTo',0,-82),('cubicTo',-20,-92,-52,-86,-58,-68),('cubicTo',-36,-66,-16,-68,0,-74),('cubicTo',16,-68,36,-66,58,-68),('cubicTo',52,-86,20,-92,0,-82),('close',)),P('#4a3a34')); c.restore()
def web(c,x,y,s):
    for i in range(5): a=i*math.pi/8; c.drawLine(x,y,x+s*math.cos(a),y+s*math.sin(a),P('#ffffff',.8,4))
    for r in (.35,.65,.95): c.drawPath(path(('moveTo',x+s*r,y),*[('lineTo',x+s*r*math.cos(i*math.pi/8),y+s*r*math.sin(i*math.pi/8)) for i in range(1,5)]),P('#ffffff',.8,4))
def out(c,s,x,y,z,h='#ffffff',o=26,mw=960):
    z=min(z,z*mw/max(1,font(z,'Black').measureText(s))); f=font(z,'Black'); w=f.measureText(s); c.drawString(s,x-w/2,y,f,P(INK,1,o)); c.drawString(s,x-w/2,y,f,P(h))
def table(c,t,l,lt,talk):
    a=l['a']; age=int(a.get('age',0)); wall=('#ffd98a','#e9c98c','#a9a5b5','#59627f')[age]
    c.drawPaint(P(wall)); [c.drawRect(skia.Rect.MakeXYWH(i*120,0,60,1200),P('#ffffff',.10)) for i in range(9)]
    rr(c,350,520,380,110,20,P('#ff4f3f')); text(c,'만두 맛집' if age<2 else '폐업' if age==2 else '문화재',540,598,70,'#ffffff','Black')
    if age>=2: web(c,0,470,260); c.save();c.translate(1080,470);c.scale(-1,1);web(c,0,0,220);c.restore()
    mm=dict(x.split(':') for x in a.get('m','').split(',') if x)
    for k,x in (('S',200),('D',880),('J',540)): v=l['who']==k; who(c,k,x,960-(22*abs(math.sin(t*10)) if v and talk>.05 else 0),1.02*(1.08 if v else 1),mm.get(k,'calm'),talk if v else 0,t,1 if x<500 else -1 if x>600 else 0,age)
    c.drawRect(skia.Rect.MakeXYWH(0,1130,W,790),P('#b9713a')); c.drawRect(skia.Rect.MakeXYWH(0,1130,W,26),P('#d98b4c'))
    c.drawOval(skia.Rect.MakeXYWH(330,1185,420,120),P(INK)); c.drawOval(skia.Rect.MakeXYWH(340,1190,400,104),P('#ffffff')); c.drawOval(skia.Rect.MakeXYWH(390,1206,300,66),P('#dfe8f2'))
    if a.get('plate','1')=='1':
        g=back(lt/.3) if 'new' in a else 1; mandu(c,540,1205-(1-g)*500,1.05*(1+.03*math.sin(t*8)),t,age==0)
        if age==3: c.drawRoundRect(skia.Rect.MakeXYWH(350,1010,380,270),40,40,P('#bfe6ff',.35)); c.drawRoundRect(skia.Rect.MakeXYWH(350,1010,380,270),40,40,P('#ffffff',1,8)); c.drawLine(390,1050,390,1150,P('#ffffff',.9,12))
def frame(c,t,l,amp):
    lt=t-l['s'];s,a=l['sc'],l['a'];k=l['who'];talk=amp if k!='N' else 0;inn='in' in a; age=int(a.get('age',0))
    c.save(); z=1+.05*min(1,lt/2)+.07*(1-ez(lt/.18))   # 컷마다 살짝 줌 펀치
    c.translate(540,960);c.scale(z,z);c.translate(-540,-960)
    if 'shake' in a and lt<.7: c.translate(math.sin(t*95)*16*(1-lt/.7),math.cos(t*80)*12*(1-lt/.7))
    if s=='table': table(c,t,l,lt,talk)
    elif s=='face':
        q=a.get('who',k); base={'S':('#ffc2b4','#ffb3a2'),'J':('#ffe69a','#ffdb78'),'D':('#bcd4ff','#aac7ff'),'B':('#c3f3de','#adebd1')}[q]
        if inn: base=('#2a1f4d','#37296a')
        if 'red' in a: base=('#ff4f3f','#ff6a58')
        rays(c,540,950,*base,t); who(c,q,540,1120-26*abs(math.sin(t*11))*(talk>.05 and not inn),2.1,a.get('mood','calm'),0 if inn else talk,t,0,age)
        if 'eat' in a:
            c.save();c.translate(540,1000+8*math.sin(t*26));mandu(c,0,0,max(.25,1.1-lt*.62),t,0);c.restore()
            for i in range(10): u=(lt*1.6+i*.1)%1; c.drawCircle(540+math.cos(i*2.4)*420*u,930+math.sin(i*2.4)*300*u+200*u*u,13*(1-u)+3,P('#fff4dc'))
        if inn: rr(c,330,455,420,96,48,P('#ffe14a')); text(c,'속마음',540,526,70,INK,'Black')
        if 'pop' in a and lt>.15: g=back((lt-.15)/.25); c.save();c.translate(540,1310);c.rotate(-5);c.scale(g,g);out(c,a['pop'].replace('_',' '),0,0,150,'#ffe14a',34,900);c.restore()
    elif s=='big':
        h={'red':('#ff4f3f','#ff6a58'),'blue':('#3d6bff','#5580ff'),'pink':('#ff7fb0','#ff95be'),'blk':('#1b1b2b','#26263c')}[a['c']]; rays(c,540,900,*h,t); g=back(lt/.2)
        c.save();c.translate(540,960);c.rotate(-5);c.scale(1.7-.7*g,1.7-.7*g);out(c,a['t'].replace('_',' '),0,80,270,'#ffffff',44,980);c.restore()
    c.restore()
    if lt<.07 and l['i']: c.drawPaint(P('#ffffff',.55*(1-lt/.07)))
    # 늘 보이는 제목(위쪽 안전 영역)
    if s!='big': rr(c,120,190,840,250,40,P(INK)); out(c,TITLE[0],540,298,92,'#ffffff',0,780); out(c,TITLE[1],540,404,104,'#ffe14a',0,780)
    # 자막: 아래 400px과 오른쪽은 유튜브 버튼 자리라 비운다
    if s!='big' and lt<l['d']+.25:
        ps=re.split(r'(?<=[.?!,])\s+',l['cap']); ph=[]
        for p in ps:
            if ph and len(ph[-1])+len(p)<13: ph[-1]+=' '+p
            else: ph.append(p)
        u=lt/l['d'];T=sum(map(len,ph));cum=0;cur=ph[-1]
        for p in ph:
            cum+=len(p)
            if u<cum/T: cur=p;break
        f=font(88,'Black'); ls=wrap(cur,f,860); b_=wrap(cur,f,f.measureText(cur)*.6); ls=b_ if len(ls)==2==len(b_) else ls; col_='#ffe14a' if inn else {'S':'#ffc4b5','J':'#ffe07a','D':'#b5d2ff','B':'#b9f5dc'}.get(k,'#ffffff')
        for i,x in enumerate(ls): out(c,x,540,1420+i*104,88,col_,28,900)
def draw(c,t):
    i=max([j for j,l in enumerate(L) if l['s']<=t] or [0]);l=L[i];t=max(t,l['s']);frame(c,t,l,R.amp(l,t-l['s']))
if __name__=='__main__':
    buf=np.zeros((H,W,4),'u1');S=skia.Surface(buf); rgba=skia.kN32_ColorType==skia.kRGBA_8888_ColorType
    if sys.argv[1]=='still':
        from PIL import Image
        xs=sys.argv[3:]; m=Image.new('RGB',(6*324,576*math.ceil(len(xs)/6)))
        for n,x in enumerate(xs):
            i,u=map(float,x.split(':'));l=L[int(i)];draw(S.getCanvas(),l['s']+u*(l['e']-l['s']));im=Image.fromarray(buf[:,:,:3].copy() if rgba else buf[:,:,2::-1].copy())
            if len(xs)==1: m=im
            else: m.paste(im.resize((324,576)),(n%6*324,n//6*576))
        m.save(sys.argv[2])
    else:
        k,N=int(sys.argv[2]),int(sys.argv[3]);T=int(END*FPS);a,b=T*k//N,T*(k+1)//N
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba' if rgba else 'bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-g','60',f'p{k}.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b): draw(S.getCanvas(),f/FPS);p.stdin.write(buf.tobytes())
        p.stdin.close();p.wait()
