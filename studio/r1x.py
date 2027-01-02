import json,sys,math,subprocess,numpy as np,soundfile as sf,skia
W,H,FPS=1920,1080,24
L=json.load(open('L.json')); END=L[-1]['e']
F=__import__('os').path.expanduser('~/.studio/fonts/Pretendard-%s.otf')
TF={k:skia.Typeface.MakeFromFile(F%k) for k in('Medium','Bold','Black')}
def font(z,w='Bold'): f=skia.Font(TF[w],z); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def col(h,a=1.0): h=h.lstrip('#'); return skia.Color(int(h[:2],16),int(h[2:4],16),int(h[4:],16),int(255*max(0,min(1,a))))
def P(h,a=1.0,st=0): 
    p=skia.Paint(Color=col(h,a),AntiAlias=True)
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    return p
FELT,DARK,CREAM,GOLD,RED='#12483c','#0a2a24','#fff6e0','#f6bd3b','#ff5a4a'
C=dict(S=dict(n='서연',m='ENFJ',c='#ff8a70',h='#5a2a22',k='#ffd9bd'),J=dict(n='지호',m='ESTP',c='#f6bd3b',h='#2b2220',k='#f0bf95'),D=dict(n='도윤',m='INTJ',c='#6fa8ff',h='#1d2333',k='#f6d0b0'),H=dict(n='하은',m='ISFP',c='#7fe0b8',h='#8a5a34',k='#ffe2cc'))
DATA=dict(S=[20,12,9,7,5,4,3,2,2,2],J=[12,12,9,7,5,4,3,2,2,2],D=[10,10,8,6,5,4,3,2,2,2],H=[0]*10)
TOT=[sum(DATA[k][i] for k in 'SJDH') for i in range(10)]; TOT2=[18,30,44,56,64,68]
assert TOT==[42,34,26,20,15,12,9,6,6,6],TOT
SC={k:round(200-sum(v)+.4*sum(TOT)) for k,v in DATA.items()}; assert SC['H']==270 and SC['S']==204,SC
ez=lambda x:(lambda x:1-(1-x)**3)(max(0,min(1,x)))
def back(x): x=max(0,min(1,x))-1; return 1+2.2*x**3+1.2*x*x
def text(c,s,x,y,z,h=CREAM,w='Bold',al='c',a=1):
    f=font(z,w); wd=f.measureText(s); x-= wd/2 if al=='c' else wd if al=='r' else 0; c.drawString(s,x,y,f,P(h,a)); return wd
def rr(c,x,y,w,h,r,p): c.drawRoundRect(skia.Rect.MakeXYWH(x,y,w,h),r,r,p)
def path(*ops):
    p=skia.Path()
    for o in ops: getattr(p,o[0])(*o[1:])
    return p
def wrap(s,f,mw):
    out=[];cur=''
    for w in s.split(' '):
        n=(cur+' '+w).strip()
        if f.measureText(n)>mw and cur: out.append(cur);cur=w
        else: cur=n
    return out+[cur]
def coin(c,x,y,r=22,a=1):
    c.drawOval(skia.Rect.MakeXYWH(x-r,y-r*.55+r*.28,2*r,r*1.1),P('#a86f12',a)); c.drawOval(skia.Rect.MakeXYWH(x-r,y-r*.55,2*r,r*1.1),P(GOLD,a)); c.drawOval(skia.Rect.MakeXYWH(x-r*.62,y-r*.34,1.24*r,r*.68),P('#ffe08a',a,max(1.5,r*.1)))
def person(c,k,x,y,s,mood='calm',talk=0,t=0,look=0):
    q=C[k]; c.save(); c.translate(x,y); c.scale(s,s); b=math.sin(t*1.9+ord(k))*3; i=ord(k)*.7
    sh={'#ff8a70':'#e06a55','#f6bd3b':'#d99a1d','#6fa8ff':'#4d83d8','#7fe0b8':'#58bd95','#f2f5fb':'#cdd5e4','#3f5fae':'#2f4a8c','#e28a34':'#b9701f','#58bd95':'#3f9c78'}.get(q['c'],q['c'])
    # back hair
    if k=='S': c.drawPath(path(('moveTo',-112,-180+b),('cubicTo',-150,-60,-140,40,-118,80),('lineTo',118,80),('cubicTo',140,40,150,-60,112,-180+b),('close',)),P(q['h']))
    if k=='H': rr(c,-118,-250+b,236,235,96,P(q['h']))
    # body
    c.drawPath(path(('moveTo',-175,460),('cubicTo',-180,90,-120,40,-48,28),('lineTo',48,28),('cubicTo',120,40,180,90,175,460),('close',)),P(q['c']))
    c.drawPath(path(('moveTo',70,35),('cubicTo',130,50,180,90,175,460),('lineTo',95,460),('cubicTo',110,170,100,90,70,35),('close',)),P(sh))
    rr(c,-34,-40+b*.5,68,92,30,P('#e5ae8a' if k!='J' else '#d59c70'))
    if k=='D': c.drawPath(path(('moveTo',-46,26),('lineTo',0,96),('lineTo',46,26),('lineTo',22,20),('lineTo',0,52),('lineTo',-22,20),('close',)),P('#f4f7ff'))
    if k=='J': c.drawPath(path(('moveTo',-60,30),('cubicTo',-30,90,30,90,60,30)),P('#fff1c4',1,14))
    if k=='H': c.drawLine(0,50,0,460,P('#eafff6',1,8)); [c.drawCircle(18,z,7,P('#eafff6')) for z in(120,180,240)]
    if k=='S': c.drawPath(path(('moveTo',-44,28),('cubicTo',-20,64,20,64,44,28)),P('#fff1ea',1,12))
    c.translate(0,b)
    # head
    c.drawCircle(-98,-118,20,P(q['k']));c.drawCircle(98,-118,20,P(q['k']))
    rr(c,-98,-225,196,205,92,P(q['k']))
    c.drawCircle(-58,-82,19,P('#ff8f7a',.35));c.drawCircle(58,-82,19,P('#ff8f7a',.35))
    h=P(q['h'])
    if k=='S': c.drawPath(path(('moveTo',-106,-120),('cubicTo',-120,-270,120,-270,106,-120),('cubicTo',90,-180,40,-196,-10,-206),('cubicTo',-40,-180,-90,-170,-106,-120),('close',)),h)
    if k=='J': c.drawPath(path(('moveTo',-104,-130),('lineTo',-122,-215),('lineTo',-82,-210),('lineTo',-76,-268),('lineTo',-30,-232),('lineTo',4,-282),('lineTo',34,-234),('lineTo',82,-262),('lineTo',82,-208),('lineTo',120,-206),('lineTo',104,-130),('cubicTo',84,-182,-84,-182,-104,-130),('close',)),h)
    if k=='D': c.drawPath(path(('moveTo',-104,-125),('cubicTo',-122,-262,20,-276,70,-246),('cubicTo',118,-236,112,-160,104,-125),('cubicTo',98,-170,80,-186,40,-190),('cubicTo',-20,-184,-84,-196,-104,-125),('close',)),h)
    if k=='H': c.drawPath(path(('moveTo',-106,-112),('cubicTo',-120,-268,120,-268,106,-112),('cubicTo',98,-150,92,-160,84,-168),('lineTo',-84,-168),('cubicTo',-92,-160,-98,-150,-106,-112),('close',)),h)
    # eyes
    bl=((t+i)%3.7)<.12; ink=P('#231a1a'); ey=-118
    for sx in(-1,1):
        ex=sx*42+look*7
        if bl or mood=='happy': c.drawPath(path(('moveTo',ex-14,ey+2),('quadTo',ex,ey-14 if mood=='happy' else ey+6,ex+14,ey+2)),P('#231a1a',1,7))
        else:
            r=15 if mood=='shock' else 11
            c.drawOval(skia.Rect.MakeXYWH(ex-r,ey-r*1.2,2*r,2.4*r),ink); c.drawCircle(ex+4,ey-5,4,P('#ffffff'))
        d={'calm':(0,0),'happy':(-6,0),'sad':(-2,12),'angry':(2,-14),'shock':(-16,0),'smirk':(0,-8 if sx>0 else 6)}[mood]
        c.drawLine(sx*62+look*7,ey-30+d[0]+d[1]*.6,sx*26+look*7,ey-30+d[0]-d[1]*.6,P(q['h'],1,8))
    if k=='D':
        for sx in(-1,1): rr(c,sx*42-31+look*7,ey-25,62,50,18,P('#26304a',1,6))
        c.drawLine(-11+look*7,ey,11+look*7,ey,P('#26304a',1,6))
    my=-58; lx=look*7
    if talk>.06: o=8+34*min(1,talk); c.drawOval(skia.Rect.MakeXYWH(lx-20,my-o/2,40,o),P('#7a2430')); c.drawOval(skia.Rect.MakeXYWH(lx-12,my+o*.12,24,o*.32),P('#ff8f8f'))
    else:
        a,bq={'calm':(0,6),'happy':(-6,24),'sad':(6,-14),'angry':(3,-8),'shock':(0,0),'smirk':(4,8)}[mood]
        if mood=='shock': c.drawOval(skia.Rect.MakeXYWH(lx-11,my-12,22,28),P('#7a2430'))
        elif mood=='smirk': c.drawPath(path(('moveTo',lx-20,my+5),('quadTo',lx+8,my+12,lx+26,my-9)),P('#7a3a34',1,7))
        else: c.drawPath(path(('moveTo',lx-24,my+a),('quadTo',lx,my+a+bq,lx+24,my+a)),P('#7a3a34',1,7))
    c.restore()
def jar(c,x,y,s,n,mx=80,t=0):
    c.save();c.translate(x,y);c.scale(s,s)
    c.drawOval(skia.Rect.MakeXYWH(-120,128,240,44),P('#000000',.28)); g=path(('moveTo',-70,-140),('lineTo',70,-140),('cubicTo',74,-100,118,-90,118,-30),('lineTo',112,120),('cubicTo',108,156,-108,156,-112,120),('lineTo',-118,-30),('cubicTo',-118,-90,-74,-100,-70,-140),('close',))
    c.drawPath(g,P('#cfeee4',.2)); c.save(); c.clipPath(g,True)
    R=np.random.RandomState(4); m=int(round(n))
    for i in range(m): row=i//7; coin(c,-90+30*(i%7)+(15 if row%2 else 0)+R.randint(-4,5),128-row*17,19)
    c.restore(); c.drawPath(g,P('#eafff6',.75,6)); c.drawLine(-88,-60,-94,70,P('#ffffff',.55,9)); rr(c,-84,-160,168,26,12,P('#eafff6')); c.restore()
def bg(c,t,red=0):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((960,430),1250,[col('#1f6b58' if not red else '#7a1f22'),col(FELT if not red else '#3d0f14'),col(DARK if not red else '#1d070b')],[0,.5,1])))
    for i in range(16):
        x=(i*263+t*(7+i%4*3))%2100-90; y=(i*177)%860+math.sin(t*.5+i)*16; c.drawCircle(x,y,3+i%3*2,P(CREAM,.07))
