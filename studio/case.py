# 치킨 수사대 "사건 파일"(1920x1080, 24fps): 탐정 닭다리가 실제 사건을 수사. 사용: case.py still a.png 줄:0.8 ... | case.py part k n
from render import *
SKY=('#4aa8ee','#bfe6ff')
C['A']=dict(n='승무원',m='',c='#3f5fae',h='#3a2420',k='#ffdcc2'); C['G']=dict(n='동료',m='',c='#3f5fae',h='#1f1a1a',k='#eab98f'); C['K']=dict(n='부기장',m='',c='#f2f5fb',h='#2a2a33',k='#f6d0b0'); C['P']=dict(n='기장',m='',c='#f2f5fb',h='#7a5a3a',k='#ffdcc2'); C['E']=dict(n='정비사',m='',c='#e28a34',h='#4a3a34',k='#f0c4a0'); C['B']=dict(n='창고 직원',m='',c='#58bd95',h='#5a5a5a',k='#f6d0b0')
def grad(pts,cs,a=1): return skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear(pts,[col(h,a) for h in cs]))
def out(c,s,x,y,z,h='#ffffff',o=30,mw=1700):
    z=min(z,z*mw/max(1,font(z,'Black').measureText(s))); f=font(z,'Black'); w=f.measureText(s); c.drawString(s,x-w/2+5,y+7,f,P(INK,1,o)); c.drawString(s,x-w/2,y,f,P(INK,1,o)); c.drawString(s,x-w/2,y,f,P(h))
def pop(c,s,x,y,z,lt,h='#ffe14a',r=-5,mw=1700):
    if lt<0: return
    g=back(lt/.24); c.save();c.translate(x,y);c.rotate(r);c.scale(1.5-.5*g,1.5-.5*g);out(c,s.replace('_',' '),0,0,z,h,z*.19,mw);c.restore()
def man(c,k,x,y,s,mood='calm',talk=0,t=0,look=0):
    pers(c,k,x,y,s,mood,talk,t,look); b=math.sin(t*1.9+ord(k))*3; c.save();c.translate(x,y+b);c.scale(s,s)
    hr=P(C[k]['h'])
    if k in 'AGKPEB': c.drawPath(path(('moveTo',-106,-118),('cubicTo',-120,-262,120,-262,106,-118),('cubicTo',92,-182,40,-192,0,-192),('cubicTo',-40,-192,-92,-182,-106,-118),('close',)),hr)
    if k in 'KP':
        c.drawPath(path(('moveTo',-13,40),('lineTo',13,40),('lineTo',20,190),('lineTo',0,220),('lineTo',-20,190),('close',)),P('#26304a')); [rr(c,q*120-32,70+i*17,64,9,4,P('#f6bd3b')) for q in(-1,1) for i in range(3)]
    if k=='K': c.drawPath(path(('moveTo',-112,-150),('cubicTo',-118,-290,118,-290,112,-150)),P('#26304a',1,20)); [rr(c,q*112-20,-160,40,76,18,P('#26304a')) for q in(-1,1)]
    if k in 'AG': c.drawPath(path(('moveTo',-10,44),('lineTo',-60,26),('lineTo',-52,74),('close',)),P('#ff4f3f')); c.drawPath(path(('moveTo',10,44),('lineTo',60,26),('lineTo',52,74),('close',)),P('#ff4f3f'))
    if k=='E': rr(c,-112,-250,224,70,34,P('#3d6bff')); rr(c,-20,-200,150,24,12,P('#3156d6'))
    if k=='B': c.drawPath(path(('moveTo',-50,-66),('quadTo',0,-92,50,-66)),P('#5a5a5a',1,15))
    c.restore()
def chick(c,x,y,s,t,talk=0,mood='calm',rot=0):   # 탐정 닭다리
    c.save();c.translate(x,y-(16*abs(math.sin(t*10))*s if talk>.05 else 0));c.rotate(rot+2*math.sin(t*2.3));c.scale(s,s)
    body=path(('moveTo',0,-190),('cubicTo',190,-190,190,60,60,140),('lineTo',-60,140),('cubicTo',-190,60,-190,-190,0,-190),('close',))
    for st in(1,0):
        p=(lambda h:P(INK,1,30) if st else P(h)); rr(c,-26,110,52,150,26,p('#fff8ea'));c.drawCircle(-26,262,36,p('#fff8ea'));c.drawCircle(26,262,36,p('#fff8ea'));c.drawPath(body,p('#e28a34'))
    c.save();c.clipPath(body,True);c.drawCircle(150,40,120,P('#c56d20'));c.drawCircle(-95,-95,26,P('#ffc277'));[c.drawCircle(a,b,r,P('#ffb25a')) for a,b,r in((-120,-30,10),(-20,105,11),(36,92,8))];c.restore()
    bl=(t%3.3)<.12
    for e in(-1,1):
        if bl: c.drawLine(e*52-22,-34,e*52+22,-34,P(INK,1,10)); continue
        R_=40 if mood=='shock' else 34; c.drawCircle(e*52-4,-34,R_,P('#ffffff'));c.drawCircle(e*52+6,-30,19 if mood!='shock' else 13,P(INK));c.drawCircle(e*52+12,-38,7,P('#ffffff'));c.drawCircle(e*98-4,20,20,P('#ff7f6a',.55))
    c.drawPath(path(('moveTo',-92,-88),('lineTo',-26,-72 if mood!='shock' else -96)),P(INK,1,13));c.drawPath(path(('moveTo',24,-76),('quadTo',60,-104,92,-84)),P(INK,1,13))
    if talk>.06: o=12+44*min(1,talk); c.drawOval(skia.Rect.MakeXYWH(-20,44-o/2,52,o),P('#7a2430'))
    elif mood=='shock': c.drawOval(skia.Rect.MakeXYWH(-8,26,32,40),P('#7a2430'))
    else: c.drawPath(path(('moveTo',-22,32),('quadTo',6,58,38,26)),P(INK,1,12))
    hat=path(('moveTo',-128,-122),('cubicTo',-130,-270,-70,-292,0,-268),('cubicTo',70,-292,130,-270,128,-122),('close',))
    c.drawPath(hat,P(INK,1,30));br=skia.Rect.MakeXYWH(-205,-158,410,64);c.drawOval(br,P(INK,1,30));c.drawPath(hat,P('#3d6bff'));c.drawRect(skia.Rect.MakeXYWH(-129,-172,258,38),P('#ffe14a'));c.drawOval(br,P('#3156d6'))
    c.drawLine(182,128,232,222,P(INK,1,50));c.drawLine(182,128,232,222,P('#ff4f3f',1,26));c.drawCircle(146,58,76,P(INK));c.drawCircle(146,58,60,P('#ffffff'));c.drawCircle(146,58,46,P('#bfeaff'));c.restore()
def sky(c,t,v=1,dark=0):
    c.drawPaint(grad([(0,0),(0,1080)],SKY if not dark else ('#1a2b57','#6d86b8')))
    for i in range(9):
        x=(i*371+t*(220+i%3*190)*v)%2700-400;y=90+(i*233)%900;k=.6+i%3*.35; [c.drawOval(skia.Rect.MakeXYWH(x+a*k,y+b*k,w*k,h*k),P('#ffffff',.55)) for a,b,w,h in((0,0,260,80),(60,-44,150,110),(150,-20,170,90))]
    for i in range(14): x=(i*283+t*2600*v)%2500-300; c.drawLine(x,(i*97)%1080,x+190,(i*97)%1080,P('#ffffff',.35,5))
def tiny(c,x,y,s,t,outm=0,rot=0):        # 작은 비행기(왼쪽으로 날아감)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.drawPath(path(('moveTo',330,-60),('lineTo',450,-230),('lineTo',540,-230),('lineTo',470,-40),('close',)),P('#2c4a86')); rr(c,430,-246,170,26,12,P('#dfe5ef'))
    if outm: c.save();c.translate(-352,-88);c.rotate(48+4*math.sin(t*30));c.scale(.36,.36);c.translate(0,-190);man(c,'P',0,0,1,'sweat',0,t);c.restore()
    c.drawPath(path(('moveTo',-500,18),('cubicTo',-470,-70,-380,-92,-300,-92),('lineTo',400,-92),('cubicTo',470,-80,540,-50,560,-36),('cubicTo',500,30,420,80,300,84),('lineTo',-340,84),('cubicTo',-440,80,-496,56,-500,18),('close',)),grad([(0,-92),(0,84)],['#ffffff','#e9edf5','#aab4c8']))
    c.drawPath(path(('moveTo',-498,24),('lineTo',520,-4),('lineTo',470,36),('lineTo',-488,44),('close',)),P('#2c4a86'))
    for i in range(16): rr(c,-240+i*38,-48,20,28,9,P('#26304a'))
    c.drawPath(path(('moveTo',-438,-52),('lineTo',-396,-84),('lineTo',-340,-84),('lineTo',-340,-46),('close',)),P('#16203a' if outm else '#7fd0ff')); rr(c,300,-70,190,62,30,P('#c3ccdc')); c.drawOval(skia.Rect.MakeXYWH(292,-70,30,62),P('#26304a'))
    c.drawPath(path(('moveTo',-60,40),('lineTo',150,40),('lineTo',330,210),('lineTo',250,214),('close',)),grad([(0,40),(0,214)],['#dfe5ef','#8f9bb5'])); c.restore()
def nose(c,t,o,sh=0):                  # 기수 확대. o: 0=정상 1=기장이 나온 정도
    if o>0:
        c.save();c.translate(700,350);c.rotate(52+3*math.sin(t*34));c.scale(.98,.98);c.translate(0,-235*o+260*(1-o)+5*math.sin(t*41)); man(c,'P',0,0,1,'sweat',0,t)
        for q in(-1,1): u=math.sin(t*26+q); c.drawPath(path(('moveTo',q*120,90),('cubicTo',q*190,40+30*u,q*170,-60,q*215,-150+40*u)),P('#f2f5fb',1,46)); c.drawCircle(q*215,-160+40*u,26,P('#ffdcc2'))
        c.restore()
    c.drawPath(path(('moveTo',60,820),('cubicTo',110,600,330,520,470,470),('lineTo',640,352),('cubicTo',700,318,900,312,1000,312),('lineTo',2000,312),('lineTo',2000,1180),('lineTo',520,1180),('cubicTo',230,1120,40,980,60,820),('close',)),grad([(0,312),(0,1150)],['#ffffff','#eef1f7','#9aa6bd']))
    c.drawPath(path(('moveTo',66,850),('lineTo',2000,790),('lineTo',2000,880),('lineTo',90,930),('close',)),P('#2c4a86'))
    w=path(('moveTo',500,486),('lineTo',652,374),('lineTo',830,366),('lineTo',830,520),('lineTo',540,536),('close',)); c.drawPath(w,P('#121a30' if o or sh else '#7fd0ff')); c.drawPath(w,P('#8f9bb5',1,16))
    c.drawPath(path(('moveTo',880,366),('lineTo',1040,370),('lineTo',1040,512),('lineTo',880,518),('close',)),P('#7fd0ff')); c.drawPath(path(('moveTo',880,366),('lineTo',1040,370),('lineTo',1040,512),('lineTo',880,518),('close',)),P('#8f9bb5',1,16))
    rr(c,1180,380,230,560,40,P('#8f9bb5',1,8)); [rr(c,1500+i*170,470,90,130,40,P('#26304a')) for i in range(3)]
    for i in range(16): a=i/16; x,y=(500+152*a*2,486-112*a*2) if a<.5 else (652+178*(a-.5)*2,374-8*(a-.5)*2); c.drawCircle(x,y-2,6,P('#5b6682'))
def boom(c,x,y,lt,t):
    if 0<lt<.7:
        a=1-lt/.7; R_=np.random.RandomState(3)
        for i in range(26): q=R_.rand()*6.28; r=lt*1500*(.4+R_.rand()); rr(c,x+math.cos(q)*r,y+math.sin(q)*r-60,26+R_.rand()*30,16,4,P('#dff3ff',a))
        c.drawPath(path(('moveTo',x-120,y+60),*[('lineTo',x+math.cos(j*.392)*(260 if j%2 else 120)*(1+lt),y+math.sin(j*.392)*(260 if j%2 else 120)*(1+lt)) for j in range(17)],('close',)),P('#ffe14a',a*.9))
def cockpit(c,t,a,talk,who,lt=0):
    c.drawPaint(grad([(0,0),(0,1080)],['#3a4766','#222b42'])); c.save(); jx=5*math.sin(t*47);jy=4*math.sin(t*39); c.translate(jx,jy)
    for x,op in((200,1),(1010,0)):
        w=path(('moveTo',x+90,110),('lineTo',x+640,110),('lineTo',x+710,470),('lineTo',x,470),('close',)); c.save();c.clipPath(w,True); sky(c,t,1); c.restore()
        if not op: c.drawPath(w,P('#bfe6ff',.28))
        c.drawPath(w,P('#8f9bb5',1,26))
        if op: [c.drawCircle(x+90+i*78,97,7,P('#121a30')) for i in range(8)]
    st=a.get('st','0')
    rr(c,1120,360,560,90,40,P('#5b6682')); man(c,'K',1390,640,1.35,a.get('km','sweat'),talk if who=='K' else 0,t,-1)
    lx=560+int(a.get('slip','0'))*0; up=-70*float(a.get('slip','0'))
    for q in(-1,1):       # 창밖에서 들어온 다리
        k=6*math.sin(t*31+q)+('kick' in a and lt>.5)*110*max(0,math.sin(lt*9+q*1.5))*q; c.drawPath(path(('moveTo',lx+q*52,90+up),('cubicTo',lx+q*60,300+up,lx+q*80+k,400+up,lx+q*66+k,560+up)),P('#26304a',1,74)); c.drawLine(lx+q*66+k,560+up,lx+q*66+k,600+up,P('#eab98f',1,40)); rr(c,lx+q*66+k-52+q*14,590+up,104,54,24,P('#151a28'))
    if st!='0':
        k2='A' if st=='1' else 'G'; man(c,k2,300 if st=='1' else 330,760,1.3,a.get('mood','angry'),talk if who in 'AG' else 0,t,1)
        hy=330 if st=='1' else 560+up
        for q in(-1,1): c.drawPath(path(('moveTo',390+q*60,830),('cubicTo',470,760,lx-100,hy+120,lx+q*62,hy)),P('#2f4a8c',1,60)); c.drawCircle(lx+q*62,hy,36,P(C[k2]['k']))
        if a.get('ice'): [c.drawCircle(lx+(i*37)%190-95,hy-40+(i*53)%110,9,P('#ffffff',.9)) for i in range(14)]
    rr(c,-60,910,2040,260,50,P('#151c2e')); [c.drawCircle(120+i*120,934,12,P(('#6fe3a8','#ffe14a','#ff6a58')[(i+int(t*6))%3],.9)) for i in range(15)]
    for i in range(20): u=(t*1.9+i*.21)%1; x=1500-1000*u+(i*67)%300;y=950-700*u+(i*91)%260; c.save();c.translate(x,y);c.rotate(t*300+i*40);rr(c,-22,-15,44,30,3,P('#ffffff',.8));c.restore()
    if a.get('fog'): c.drawPaint(P('#ffffff',.55*(.7+.3*math.sin(t*3))))
    c.restore()
def bolt(c,x,y,r,L_,h='#c9d2e2',rot=0):
    c.save();c.translate(x,y);c.rotate(rot); g=['#7d89a3',h,'#ffffff',h,'#6b768f']
    c.drawPath(path(('moveTo',-r*2,-40),('lineTo',r*2,-40),('lineTo',r,r*1.1),('lineTo',-r,r*1.1),('close',)),grad([(-r*2,0),(r*2,0)],g)); rr(c,-r,r,2*r,L_,8,grad([(-r,0),(r,0)],g))
    for i in range(int(L_/22)): c.drawLine(-r,r+20+i*22,r,r+10+i*22,P('#4b5570',.75,6))
    c.drawLine(-r*.8,-36,r*.8,-36,P('#4b5570',1,14)); c.restore()
def shop(c,t,a,talk,who):
    c.drawPaint(grad([(0,0),(0,1080)],['#141a2c','#2a2438']))
    for i in range(40):
        x=980+(i%8)*112;y=130+(i//8)*128; rr(c,x,y,100,112,10,P('#4b5570')); rr(c,x+14,y+18,72,34,4,P('#d8cfae',.55)); c.drawLine(x+22,y+36,x+70,y+36,P('#8a8266',.5,5)); c.drawCircle(x+50,y+82,9,P('#c9d2e2'))
    c.drawPath(path(('moveTo',620,0),('lineTo',700,0),('lineTo',1180,1080),('lineTo',80,1080),('close',)),P('#ffe9a8',.20)); m=a.get('mood','calm'); man(c,'E',520 if 'b' in a else 620,690,1.7,m,talk if who=='E' else 0,t,1)
    if 'b' in a: man(c,'B',1400,690,1.7,'calm',talk if who=='B' else 0,t,-1)
    if 'pick' in a: bolt(c,980,520,30,120,rot=-12); bolt(c,1160,520,26,120,rot=10); text(c,'?',1070,420,150,'#ffe14a','Black')
def frame2(c,t,l,am):
    lt=t-l['s'];s,a=l['sc'],l['a'];D=l['d'];u=min(1,lt/D);k=l['who'];talk=am if k!='N' else 0
    c.save(); z=1+.05*u; c.translate(960,480);c.scale(z,z);c.translate(-960,-480)
    if 'shake' in a and lt<.8: c.translate(math.sin(t*95)*26*(1-lt/.8),math.cos(t*80)*20*(1-lt/.8))
    if s=='nose':
        sky(c,t); o=float(a.get('out','0')); b=float(a.get('bang','-1')); oo=ez((lt-.25)/.5) if 'go' in a else o
        c.translate(0,130); nose(c,t,oo,1 if b>=0 and lt>b else 0); b>=0 and boom(c,660,430,lt-b,t)
    elif s=='fly': sky(c,t,.6,'dark' in a); tiny(c,960-60*u,520+14*math.sin(t*2),1.25 if 'z' not in a else float(a['z']),t,'out' in a,float(a.get('r','0')))
    elif s=='cock': cockpit(c,t,a,talk,k,lt)
    elif s=='det':
        rays(c,960,520,*(('#ffc93c','#ffd95f') if 'c' not in a else ('#ff4f3f','#ff6a58') if a['c']=='red' else ('#3d6bff','#5580ff')),t); chick(c,560 if 'pop' in a else 960,500,1.25,t,talk,a.get('mood','calm'))
    elif s=='face': rays(c,960,520,*{'A':('#bcd4ff','#aac7ff'),'P':('#ffe69a','#ffdb78'),'E':('#ffcf9e','#ffc48a'),'B':('#c3f3de','#adebd1'),'G':('#bcd4ff','#aac7ff')}[a.get('who',k)],t); man(c,a.get('who',k),620 if 'pop' in a else 960,650,2.0,a.get('mood','calm'),talk,t)
    elif s=='big': h={'red':('#ff4f3f','#ff6554'),'blue':('#3d6bff','#5580ff'),'blk':('#1b1b2b','#26263c'),'grn':('#2fae78','#45c08c')}[a['c']]; rays(c,960,480,*h,t); pop(c,a['t'],960,560,float(a.get('z','220')),lt)
    elif s=='land':
        c.drawPaint(grad([(0,0),(0,760)],['#8fd0ff','#ffe9c8'])); c.drawRect(skia.Rect.MakeXYWH(0,700,1920,400),P('#7fbf6a')); c.drawRect(skia.Rect.MakeXYWH(0,760,1920,210),P('#5b6273')); [c.drawRect(skia.Rect.MakeXYWH((i*300+t*(900*(1-u)+60))%2300-300,856,160,14),P('#ffffff')) for i in range(8)]
        y=430+290*ez(u/.55); tiny(c,960,y,1.1,t,1,-5*(1-ez(u/.55))); u>.5 and [c.drawCircle(1120+i*60+60*u,850-i%3*24,40+i*6,P('#ffffff',.5*(1-u))) for i in range(8)]
    elif s=='wind':     # 창문 단면: 안쪽 공기가 민다
        c.drawRect(skia.Rect.MakeXYWH(0,0,960,1080),P('#ffd9a0')); c.save();c.clipRect(skia.Rect.MakeXYWH(960,0,960,1080));sky(c,-t,.5);c.restore(); q=14*math.sin(t*14)*u
        c.drawRect(skia.Rect.MakeXYWH(915,0,90,230),P('#8f9bb5')); c.drawRect(skia.Rect.MakeXYWH(915,750,90,330),P('#8f9bb5')); c.drawRect(skia.Rect.MakeXYWH(1005+q,150,70,690),P('#7fd0ff')); c.drawRect(skia.Rect.MakeXYWH(1005+q,150,70,690),P('#ffffff',.9,8))
        for y in(190,800): rr(c,930,y-16,175,32,6,P('#5b6682')); rr(c,1082+q,y-34,34,68,8,P('#3a4766')); 'hl' in a and c.drawCircle(1040,y,110+12*math.sin(t*9),P('#ff4f3f',1,16))
        for i in range(5): x=190+((t*260+i*40)%300); yy=300+i*95; c.drawLine(x,yy,x+270,yy,P('#ff4f3f',1,26)); c.drawPath(path(('moveTo',x+340,yy),('lineTo',x+262,yy-44),('lineTo',x+262,yy+44),('close',)),P('#ff4f3f'))
        out(c,'비행기 안',330,190,96,'#ffffff',24); out(c,'바깥',1520,190,96,'#ffffff',24)
    elif s=='cnt':      # 나사 90개 중 84개
        rays(c,960,480,'#26304a','#2e3a58',t); n=int(a.get('bad','0'))*ez(lt/(D*.7))
        for i in range(90): x=255+(i%18)*83;y=230+(i//18)*120; b_=i<n; c.drawCircle(x,y,32,P('#ff4f3f' if b_ else '#c9d2e2')); c.drawLine(x-15,y,x+15,y,P(INK,.8,8)); c.drawLine(x,y-15,x,y+15,P(INK,.8,8))
        pop(c,a['t'],960,150,120,lt-.1,'#ffe14a',0)
    elif s=='cmp':
        rays(c,960,480,'#3d6bff','#5580ff',t); bolt(c,620,330,62,360); bolt(c,1300,330,54,360,'#ffb3a8'); out(c,'맞는 나사',620,200,90); out(c,'끼운 나사',1300,200,90,'#ffb3a8'); 'mm' in a and pop(c,'0.66mm',960,850,190,lt-.25)
    elif s=='shop': shop(c,t,a,talk,k)
    elif s=='old': rays(c,960,480,'#4a2a5a','#58346a',t); bolt(c,620,330,62,360); bolt(c,1300,330,62,270,'#ffe08a'); out(c,'맞는 길이',620,200,90); out(c,'원래 있던 나사',1300,200,90,'#ffe08a'); pop(c,'4년 동안!',960,820,150,lt-D*.6,'#ff8a78')
    elif s=='lift':
        c.drawPaint(grad([(0,0),(0,1080)],['#0d1222','#26304a'])); [c.drawRect(skia.Rect.MakeXYWH(560,(i*220-t*-1500)%1320-220,800,16),P('#5b6682')) for i in range(6)]; c.drawRect(skia.Rect.MakeXYWH(540,0,24,1080),P('#8f9bb5'));c.drawRect(skia.Rect.MakeXYWH(1356,0,24,1080),P('#8f9bb5')); c.save();c.translate(960+6*math.sin(t*50),470);c.rotate(2*math.sin(t*9));rr(c,-250,-300,500,600,20,P('#c9d2e2'));rr(c,-215,-250,430,520,10,P('#ffe9a8'));c.save();c.clipRect(skia.Rect.MakeXYWH(-215,-250,430,520));man(c,'A',0,70,1.15,'shock',0,t);c.restore();c.drawPath(path(('moveTo',0,-300),('cubicTo',50,-380,-50,-430,30,-520)),P('#8f9bb5',1,14));c.restore()
    c.restore()
    if 'pop' in a: pop(c,a['pop'],1340,a.get('py') and float(a['py']) or 470,float(a.get('pz','170')),lt-float(a.get('pd','.2')),mw=980)
    if 'tag' in a: g=min(1,lt/.2); w=font(66,'Black').measureText(a['tag'].replace('_',' '))+90; rr(c,70-40*(1-g),150,w,108,24,P('#ff4f3f',g)); text(c,a['tag'].replace('_',' '),115-40*(1-g),227,66,'#ffffff','Black','l',g)
    if lt<.06 and l['i']: c.drawPaint(P('#ffffff',.35))
    if lt<D+.3:
        ps=re.split(r'(?<=[.?!])\s+',l['cap']); ph=[]
        for p in ps:
            if ph and len(ph[-1])+len(p)<22: ph[-1]+=' '+p
            else: ph.append(p)
        T=sum(map(len,ph));cum=0;cur=ph[-1]
        for p in ph:
            cum+=len(p)
            if u<cum/T: cur=p;break
        f=font(70,'Black'); ls=wrap(cur,f,1600); b=wrap(cur,f,f.measureText(cur)*.58); ls=b if len(ls)==2==len(b) else ls
        for i,x in enumerate(ls): out(c,x,960,1020-(len(ls)-1-i)*86,70,{'N':'#ffffff','M':'#ffe14a','A':'#b5d2ff','G':'#b5d2ff','E':'#ffc48a','B':'#b9f5dc'}.get(k,'#ffffff'),22)
    c.drawRect(skia.Rect.MakeXYWH(0,1070,W*t/END,10),P('#ff4f3f'))
    ct=t-next(x['s'] for x in L if x['ch']==l['ch'])
    if l['ch'][0] and ct<2.2 and s!='big': g=min(1,ct/.2,(2.2-ct)/.2); w=font(48,'Black').measureText(l['ch'][1])+80; rr(c,960-w/2,24-90*(1-g),w,84,42,P(INK)); text(c,l['ch'][1],960,84-90*(1-g),48,'#ffe14a','Black')
def draw(c,t):
    i=max([j for j,l in enumerate(L) if l['s']<=t] or [0]);l=L[i];t=max(t,l['s']);frame2(c,t,l,amp(l,t-l['s']))
if __name__=='__main__':
    buf=np.zeros((H,W,4),'u1');S=skia.Surface(buf); rgba=skia.kN32_ColorType==skia.kRGBA_8888_ColorType
    if sys.argv[1]=='still':
        from PIL import Image
        xs=sys.argv[3:]; m=Image.new('RGB',(1920,270*math.ceil(len(xs)/4)))
        for n,x in enumerate(xs):
            i,u=map(float,x.split(':'));l=L[int(i)];draw(S.getCanvas(),l['s']+u*(l['e']-l['s']));m.paste(Image.fromarray(buf[:,:,:3].copy() if rgba else buf[:,:,2::-1].copy()).resize((480,270)),(n%4*480,n//4*270))
        m.save(sys.argv[2])
    else:
        k,N=int(sys.argv[2]),int(sys.argv[3]);T=int(END*FPS);a,b=T*k//N,T*(k+1)//N
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba' if rgba else 'bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-g','48',f'p{k}.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b): draw(S.getCanvas(),f/FPS);p.stdin.write(buf.tobytes())
        p.stdin.close();p.wait()
