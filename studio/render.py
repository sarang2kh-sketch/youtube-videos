import sys,math,json,subprocess,re,numpy as np,soundfile as sf
from r1x import *
L=json.load(open('L.json')); END=L[-1]['e']
INK,PAPER='#2b1d1a','#fff3d6'
CO=dict(red='#ff4f3f',blue='#3d6bff',pink='#ff7fb0',yel='#ffc93c')
def rays(c,x,y,a,b,t):
    c.drawPaint(P(a))
    for i in range(12):
        q=i*math.pi/6+t*.12; c.drawPath(path(('moveTo',x,y),('lineTo',x+2400*math.cos(q),y+2400*math.sin(q)),('lineTo',x+2400*math.cos(q+.26),y+2400*math.sin(q+.26)),('close',)),P(b))
def pers(c,k,x,y,s,mood='calm',talk=0,t=0,look=0):
    m={'sweat':'sad','cry':'sad'}.get(mood,mood)
    if mood in('sweat','shock'): x+=math.sin(t*46)*2.2*s
    if mood=='angry': y+=math.sin(t*38)*2*s
    person(c,k,x,y,s,m,talk,t,look); c.save();c.translate(x,y);c.scale(s,s)
    def drop(a,b,z,h='#58b7ff'): c.drawPath(path(('moveTo',a,b-z*1.5),('cubicTo',a+z*1.3,b,a+z*.9,b+z,a,b+z),('cubicTo',a-z*.9,b+z,a-z*1.3,b,a,b-z*1.5),('close',)),P(h))
    if mood=='sweat': u=t%1.1/1.1; drop(88,-205+70*u,15); drop(-92,-180+60*((u+.5)%1),12); drop(60,-232+30*u,10)
    if mood=='cry':
        for sx in(-1,1): rr(c,sx*42-9,-102,18,70,9,P('#7cc8ff')); drop(sx*46,-22+34*(t*1.6%1),11)
    if mood=='angry':
        for q in range(4): c.save();c.translate(88,-212);c.rotate(90*q);c.drawPath(path(('moveTo',7,24),('quadTo',7,7,24,7)),P('#ff3b30',1,8));c.restore()
    if mood=='shock':
        for q in range(5): a=-2.5+q*.47; c.drawLine(150*math.cos(a),-130+150*math.sin(a),188*math.cos(a),-130+188*math.sin(a),P(INK,1,9))
    c.restore()
def bill(c,x,y,s=1,rot=0,kind=0,a=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s); h,d=(('#7cc46a','#3f8a3c'),('#7fb4e8','#3a72b5'))[kind]
    rr(c,-150,-70,300,140,12,P(h,a)); rr(c,-136,-56,272,112,8,P(d,a,5)); c.drawCircle(70,0,38,P('#eaf7df',a)); text(c,'만원' if kind==0 else '천원',-45,22,58,d,'Black',a=a); c.restore()
def leg(c,x,y,s,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s); rr(c,-9,20,18,80,9,P('#fff8ea'));c.drawCircle(-9,100,13,P('#fff8ea'));c.drawCircle(9,100,13,P('#fff8ea'))
    c.drawPath(path(('moveTo',0,-78),('cubicTo',70,-78,62,10,18,42),('lineTo',-18,42),('cubicTo',-62,10,-70,-78,0,-78),('close',)),P('#b9601c')); c.drawPath(path(('moveTo',-6,-64),('cubicTo',40,-66,42,0,8,30),('lineTo',-12,30),('cubicTo',-48,4,-50,-60,-6,-64),('close',)),P('#e28a34')); c.drawCircle(-18,-34,10,P('#ffc277'));c.drawCircle(8,-8,6,P('#ffc277')); c.restore()
def food(c,x,y,k,t):
    if k=='0': c.drawOval(skia.Rect.MakeXYWH(x-190,y-40,380,90),P('#ffffff')); c.drawOval(skia.Rect.MakeXYWH(x-140,y-24,280,58),P('#e7ddc8')); return
    if k=='mu':
        rr(c,x-120,y-70,240,120,20,P('#ffffff')); rr(c,x-120,y-70,240,30,14,P('#cfe8ff'))
        for i in range(14): rr(c,x-98+(i%7)*29,y-28+(i//7)*32,23,23,4,P('#f2f7ea')); rr(c,x-98+(i%7)*29,y-28+(i//7)*32,23,23,4,P('#b9cfa4',1,2))
        return
    for j in range(int(k)):
        X=x+(j-(int(k)-1)/2)*400
        for i,(a,b,r) in enumerate(((-110,-60,-38),(-50,-92,-14),(20,-96,10),(90,-66,32),(-10,-52,0))): leg(c,X+a,y+b,.95,r+160)
        c.drawPath(path(('moveTo',X-190,y-50),('lineTo',X+190,y-50),('lineTo',X+160,y+70),('lineTo',X-160,y+70),('close',)),P('#ff4f3f')); rr(c,X-90,y-28,180,70,14,P('#fff3d6')); text(c,'치킨',X,y+26,54,'#ff4f3f','Black')
def room(c,t,l,lt,talk):
    a=l['a']; c.drawPaint(P('#ffd98a')); 
    for i in range(14): c.drawRect(skia.Rect.MakeXYWH(i*150,0,75,760),P('#ffd07a'))
    rr(c,830,140,260,150,18,P('#fff7e8')); text(c,'금요일',960,200,46,'#ff4f3f','Black'); text(c,'치킨의 날',960,258,46,INK,'Black')
    mm=dict(x.split(':') for x in a['m'].split(',')) if 'm' in a else {}
    for k,x in dict(S=330,J=750,D=1170,H=1590).items(): w=l['who']==k; pers(c,k,x,560-(14*abs(math.sin(t*9)) if w and talk>.05 else 0),1.12*(1.06 if w else 1),mm.get(k,'happy' if a['chick'] in'12' else 'calm'),talk if w else 0,t,1 if x<960 else -1)
    c.drawRect(skia.Rect.MakeXYWH(0,735,W,345),P('#b9713a')); c.drawRect(skia.Rect.MakeXYWH(0,735,W,26),P('#d98b4c')); food(c,960,800,a['chick'],t)
def popt(c,s,x,y,lt,h='#ffe14a',z=104):
    g=back((lt-.18)/.28)
    if lt<.18: return
    s=s.replace('_',' '); z=min(z,z*640/max(1,font(z,'Black').measureText(s))); c.save();c.translate(x,y);c.rotate(-6);c.scale(g,g); f=font(z,'Black'); w=f.measureText(s); p=P(INK,1,26); c.drawString(s,-w/2,0,f,p); c.drawString(s,-w/2,0,f,P(h)); c.restore()
def box(c,x,y,s,op):
    c.save();c.translate(x,y);c.scale(s,s); c.drawOval(skia.Rect.MakeXYWH(-260,150,520,60),P('#000000',.18)); rr(c,-220,-120,440,300,26,P('#ff7f6a')); rr(c,120,-120,100,300,26,P('#e0614e')); c.save();c.translate(-220,-120);c.rotate(-128*op);rr(c,-14,-50,468,64,20,P('#ffa08f'));c.drawRect(skia.Rect.MakeXYWH(150,-30,150,14),P('#7a2a20'));c.restore(); rr(c,-130,-20,260,120,18,P(PAPER)); text(c,'치킨값',0,62,76,'#ff4f3f','Black'); c.restore()
MBC=['#8fb7ff','#7fe0b8','#c6a0ff','#ffd25e']
def frame(c,t,l,prev,amp):
    lt=t-l['s'];s,a=l['sc'],l['a'];dur=l['e']-l['s'];talk=amp if l['who']!='N' else 0;k=l['who'];mood=a.get('mood','calm')
    c.save()
    if 'rew' in a and lt<.9: c.translate(math.sin(t*90)*9,0)
    if s in('room','face','intr'): z=1.0+.03*min(1,lt/5); c.translate(960,500);c.scale(z,z);c.translate(-960,-500)
    if s=='room': room(c,t,l,lt,talk)
    elif s=='face':
        q=a.get('who',k); base={'S':('#ffc2b4','#ffb3a2'),'J':('#ffe69a','#ffdb78'),'D':('#bcd4ff','#aac7ff'),'H':('#c3f3de','#adebd1')}[q]
        if 'red' in a or mood=='angry': base=('#ff6a55','#ff5742')
        rays(c,960,520,*base,t); x=640 if 'tag' in a or 'pop' in a else 960; b=18*abs(math.sin(t*9)) if talk>.05 else 0
        pers(c,q,x,660-b+50*(1-ez(lt/.25)),2.0,mood,talk,t,1 if x<900 else 0)
        if 'tag' in a: text(c,C[q]['n'],1390,380,190,INK,'Black'); rr(c,1390-190,430,380,120,60,P(INK)); text(c,C[q]['m'],1390,515,80,C[q]['c'],'Black')
        if 'pop' in a: popt(c,a['pop'],1380,720 if 'tag' in a else 480,lt,'#ffffff' if base[0]=='#ff6a55' else '#ffe14a',120)
    elif s=='big':
        h=CO[a['c']]; d={'#ff4f3f':'#ff6554','#3d6bff':'#5580ff','#ff7fb0':'#ff95be'}[h]; rays(c,960,480,h,d,t); w=a['t'].replace('_',' '); z=190
        while font(z,'Black').measureText(w)>1700: z-=4
        g=back(lt/.25); c.save();c.translate(960,490);c.rotate(-4);c.scale(1.6-.6*g,1.6-.6*g); f=font(z,'Black'); wd=f.measureText(w); c.drawString(w,-wd/2+8,z*.35+10,f,P(INK,1,34)); c.drawString(w,-wd/2,z*.35,f,P(INK,1,30)); c.drawString(w,-wd/2,z*.35,f,P('#ffffff')); c.restore()
    elif s=='vote':
        rays(c,960,480,'#ffc93c','#ffd257',t); text(c,a.get('t','범인은 누구?').replace('_',' '),960,135,104,INK,'Black')
        for i,q in enumerate('SJDH'):
            g=back((lt-.08*i)/.35);x=285+i*450;y=520+80*(1-g)-(14 if int(t*3)%4==i else 0); rr(c,x-196,y-320,392,620,36,P(INK)); rr(c,x-184,y-308,368,596,28,P(C[q]['c'])); c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x-184,y-308,368,596),28,28),True);pers(c,q,x,y+70,1.02,['calm','smirk','calm','happy'][i],0,t);c.restore(); rr(c,x-184,y+168,368,120,24,P(PAPER)); text(c,q and C[q]['n'],x,y+252,80,INK,'Black')
        if l['pause']>=1:
            u=(lt-l['d'])/l['pause']; u>0 and (rr(c,360,868,1200,34,17,P(INK)),rr(c,366,874,max(22,1188*(1-u)),22,11,P('#ff4f3f')))
    elif s=='box':
        rays(c,960,560,'#9fe3ff','#b4eaff',t); n=int(a['n']); op=ez((lt-.2)/.4) if n else (ez((lt-1.6)/.5) if 'open' in a else 0); 
        if 'rule' in a:
            box(c,960,610,1.35,0)
            for i,q in enumerate('SJDH'): u=(lt-.7-i*.5)/.6; x0=260+i*466; 0<u<1 and bill(c,x0+(960-x0)*u,260+130*u-120*math.sin(u*3.14),.8*(1-.3*u),20*u)
            text(c,'각자 만 원씩, 몰래!',960,150,100,INK,'Black')
        elif not n: box(c,960+(math.sin(t*50)*6 if lt<1.5 else 0),560,1.5,op)
        else:
            box(c,960,700,1.05,1); N=max(4,n)
            for i in range(N):
                x=960+(i-(N-1)/2)*(400 if N==4 else 345)
                if i<n: u=ez((lt-.2-i*(.55 if 'rew' not in a else .1))/.3); u>0 and bill(c,x,700-440*u,1.1 if N==4 else 1,(-6,4,-3,5,8)[i],0)
                else: g=ez((lt-2)/.3); rr(c,x-165,183,330,154,16,P('#ff4f3f',g,8)); text(c,'?',x,312,140,'#ff4f3f','Black',a=g)
    elif s=='intr':
        q=a['who']; c.drawPaint(P('#232a3d')); c.drawPath(path(('moveTo',860,120),('lineTo',1060,120),('lineTo',1560,1080),('lineTo',360,1080),('close',)),P('#ffe9a8',.24)); c.drawLine(960,0,960,70,P('#10141f',1,10)); c.drawPath(path(('moveTo',900,66),('lineTo',1020,66),('lineTo',1080,140),('lineTo',840,140),('close',)),P('#ffc93c')); c.drawOval(skia.Rect.MakeXYWH(850,122,220,36),P('#fff6cf'))
        x=960 if not('card' in a or 'pop' in a) else 660; pers(c,q,x,640-(10*abs(math.sin(t*9)) if talk>.05 else 0),1.6,mood,talk,t); c.drawRect(skia.Rect.MakeXYWH(0,830,W,250),P('#5b6277')); c.drawRect(skia.Rect.MakeXYWH(0,830,W,18),P('#7d86a0')); rr(c,70,60,330,84,20,P('#ff4f3f')); text(c,f'용의자 {"SJDH".index(q)+1}',235,121,56,'#ffffff','Black')
        if 'card' in a:
            g=back((lt-.3)/.3); g>0 and lt>.3 and (c.save(),c.translate(1390,440),c.rotate(4),c.scale(g,g),rr(c,-330,-190,660,380,20,P(PAPER)),text(c,f'{C[q]["n"]}의 진술',0,-100,58,'#a06a4a','Bold'),text(c,a['card'].replace('_',' '),0,10,min(84,84*600/font(84,'Black').measureText(a['card'])),INK,'Black'),(bill(c,-60,110,.62,-4,1),bill(c,-10,112,.62,2,1),bill(c,50,110,.62,7,1)) if q=='H' else bill(c,0,110,.68,{'S':0,'J':-14,'D':0}[q],0),c.restore())
        elif 'pop' in a: popt(c,a['pop'],1390,470,lt)
    elif s=='clue':
        rays(c,960,480,'#ff4f3f','#ff6554',t)
        for i,(h,kd) in enumerate((('통에서 나온 돈',0),('하은이 냈다는 돈',1))): g=back((lt-.1-.5*i)/.3); x=500+i*920; lt>.1+.5*i and (c.save(),c.translate(x,470),c.scale(g,g),rr(c,-380,-290,760,560,34,P(PAPER)),text(c,h,0,-190,72,INK,'Black'),[bill(c,-70+j*70 if kd==0 else -130+j*28,(-40+j*80) if kd==0 else 40+(j%3)*20,.95,(-6,3,7)[j%3],kd) for j in range(3 if kd==0 else 10)],c.restore())
        g=back((lt-1.5)/.3); lt>1.5 and (c.drawCircle(960,470,112*g,P(INK)),text(c,'≠',960,530,170*max(.1,g),'#ffe14a','Black'))
    elif s=='weeks':
        rays(c,960,480,'#ffe8b8','#ffefcb',t); kk=int(a['k']); n=kk if kk>1 else 1
        for i in range(4):
            x=285+i*450; on=i<n; g=back(lt/.3) if i==n-1 and kk>1 else 1; c.save();c.translate(x,470);c.scale(g,g) if on else None; rr(c,-200,-370,400,760,32,P('#ffffff' if on else '#e6d3a8',1 if on else .6)); text(c,f'{i+1}주',0,-280,76,INK,'Black',a=1 if on else .4)
            if on:
                for j in range(3-i): bill(c,0,-170+j*105,.68,(-4,3,-2)[j])
                if i==3: text(c,'0원',0,0,150,'#ff4f3f','Black')
                y=230
                for j,q in enumerate('SJDH'):
                    out=(q=='H')or(q=='S' and i>0)or(q=='J' and i>1)or i>2
                    # 화면에서는 누가 안 냈는지 아직 숨긴다
                text(c,f'{3-i}장' if i<3 else '텅텅',0,310,92,INK,'Black')
            c.restore()
    elif s=='phone':
        rays(c,960,480,'#ffc93c','#ffd257',t)
        if a['k']=='1': pers(c,'J',620,680,1.9,'sweat',talk,t,1); rr(c,760,440,70,180,22,P(INK)); popt(c,'0원어치 주문',1390,470,lt,'#ffffff',130)
        else: g=back((lt-.9)/.35); lt>.9 and (c.save(),c.translate(960,520),c.scale(2.6*g,2.6*g),food(c,0,0,'mu',t),c.restore()); popt(c,'치킨 무 14개',960,200,lt-1,'#ffffff',150)
    elif s=='study':
        kk=int(a['k']); rays(c,960,480,'#c9dcff','#d6e5ff',t)
        if kk==1: bill(c,960,420,2.2,math.sin(t*3)*6); text(c,'진짜 있는 실험입니다',960,760,92,INK,'Black')
        else:
            for i in range(10):
                u=back((lt-.05*i)/.3) if kk==2 else 1; h='#ff7f6a' if i<5 else ('#3a3f55' if kk==3 and i<8 else '#a9b6d6'); x=240+i*160; c.save();c.translate(x,420-(16*abs(math.sin(t*6+i)) if (kk==2 and i<5)or(kk==3 and 5<=i<8) else 0));c.scale(u,u);c.drawCircle(0,-90,54,P(h));rr(c,-62,-26,124,170,50,P(h));c.drawCircle(-18,-95,7,P('#ffffff'));c.drawCircle(18,-95,7,P('#ffffff'));c.restore()
            text(c,'“너 내면 나도 낼게” 약 5명',560 if kk==3 else 620,690,66,'#d94a35','Black'); kk==3 and text(c,'“난 안 내” 약 3명',1390,690,66,'#3a3f55','Black'); text(c,'Fischbacher 외(2001). 비율은 실험마다 달라요',960,800,36,INK,'Medium',a=.7)
    elif s=='domino':
        rays(c,960,480,'#ff7fb0','#ff95be',t)
        for i,q in enumerate('HSJD'):
            st=(.2,1.7,3.6,5.3)[i]*l['d']/6.6; g=ez((lt-st-.25)/.35); x=230+i*420; c.save();c.translate(x+130,760);c.rotate(24*g);c.translate(-130,-760); rr(c,-150,230,300,530,30,P(C[q]['c'])); c.save();c.clipRect(skia.Rect.MakeXYWH(-150,230,300,530));pers(c,q,0,560,.95,'sweat' if q=='H' else 'angry' if g>.5 else 'calm',0,t);c.restore(); rr(c,-150,660,300,100,24,P(PAPER)); text(c,'안 내' if g>.5 or q=='H' else '낼까?',0,733,64,'#ff4f3f' if g>.5 or q=='H' else INK,'Black'); c.restore()
    elif s=='chat':
        rays(c,960,480,'#9fe3ff','#b4eaff',t); rr(c,530,40,860,830,50,P(INK)); rr(c,548,58,824,794,38,P('#eaf3ff')); text(c,'치킨 원정대 (4)',960,125,50,INK,'Black')
        for i,(me,x0,d) in enumerate(((1,'얘들아 금요일 7시!',0),(1,'다들 뭐 먹을래?',.9),(1,'...',1.9),(0,'ㅇㅇ',2.9),(1,'그래^^',4.0))):
            if lt>d: g=back((lt-d)/.25); w=font(50).measureText(x0)+70; x=1340-w if me else 580; y=170+i*130; rr(c,x,y+16*(1-g),w,98,36,P('#ffe14a' if me else '#ffffff')); text(c,x0,x+35,y+67+16*(1-g),50,INK,'Bold','l')
    elif s=='tf':
        kk=int(a['k'])
        for i,(q,h,d) in enumerate((('D','#6fa8ff','T'),('S','#ff8a70','F'))):
            on=kk in(1,4) or kk==2+i; c.drawRect(skia.Rect.MakeXYWH(960*i,0,960,1080),P(h)); text(c,d,480+960*i,290,300,'#ffffff','Black',a=.95 if on else .35); pers(c,q,480+960*i,770,1.5,'calm' if i==0 else 'happy' if kk==1 else 'sad',talk if k==q else 0,t); not on and c.drawRect(skia.Rect.MakeXYWH(960*i,0,960,1080),P(INK,.45))
        c.drawRect(skia.Rect.MakeXYWH(952,0,16,1080),P('#ffffff'))
    elif s=='mb':
        i=int(a['k']); h=MBC[i%4]; rays(c,960,430,h,h+'' if 0 else {'#8fb7ff':'#a2c3ff','#7fe0b8':'#96e7c6','#c6a0ff':'#d0b0ff','#ffd25e':'#ffdb7c'}[h],t); g=back(lt/.22); q='SJDH'[(1 if a['t'][1:]=='STP' or a['t'][0]=='E' and 'T' in a['t'] else 2 if 'T' in a['t'] else 0 if a['t'][0]=='E' else 3)]
        md={'ISFJ':'sweat','INFJ':'smirk','ISTP':'sad','ISFP':'shock','INFP':'cry','ESTP':'smirk','ESFP':'happy','ENFP':'happy','ENTP':'smirk','ESTJ':'angry','ESFJ':'happy','ENFJ':'angry'}.get(a['t'],'calm')
        pers(c,q,480,640,1.7,md if lt>.9 else 'calm',0,t,1); c.save();c.translate(1290,300);c.scale(.7+.3*g,.7+.3*g);text(c,a['t'],0,70,260,INK,'Black');c.restore()
        body=l['cap'].split('. ',1)[1]; fb=font(74,'Black'); ls=wrap(body,fb,900); bb=wrap(body,fb,fb.measureText(body)*.6); ls=bb if len(ls)==2 and len(bb)==2 else ls; [lt>.75 and text(c,x,1290,520+j*96,74,INK,'Black') for j,x in enumerate(ls)]; text(c,f'{i+1}/16',1850,90,46,INK,'Black','r',.6)
    elif s=='tips':
        kk=int(a['k']); rays(c,960,480,'#7fe0b8','#96e7c6',t)
        for i,(h,d) in enumerate((('투명한 통','누가 냈는지 보이게'),('그냥 말하기','“오늘 돈이 없어!”'))):
            x=500+i*920; on=i<kk; g=back(lt/.3) if i==kk-1 else 1; c.save();c.translate(x,460);c.scale(g,g); rr(c,-390,-330,780,680,40,P(PAPER if on else '#5fc79f')); 
            if on:
                text(c,h,0,200,110,INK,'Black');text(c,d,0,290,58,'#a06a4a','Bold')
                if i==0: [bill(c,0,40-j*50,.7,(-5,4,-2,6)[j]) for j in range(4)]; rr(c,-170,-210,340,300,30,P('#58b7ff',.3)); rr(c,-170,-210,340,300,30,P('#3a72b5',1,10))
                else: c.save();c.clipRect(skia.Rect.MakeXYWH(-390,-330,780,425));pers(c,'H',0,20,.95,'happy',.5+.5*math.sin(t*12),t);c.restore()
            c.restore()
    c.restore()
    if 'rew' in a:
        c.drawPaint(P('#2b3a7a',.18)); [c.drawRect(skia.Rect.MakeXYWH(0,(y*54+t*90)%1080,W,4),P('#ffffff',.10)) for y in range(20)]
        if int(t*3)%2==0: text(c,'◀◀ 다시 보기' if 0 else '다시 보기',70,960 if s=='box' else 230,70,'#ffffff','Black','l'); 
    # captions
    if s!='mb' and lt<l['d']+.3:
        ps=re.split(r'(?<=[.?!])\s+',l['cap']); ph=[]
        for p in ps:
            if ph and len(ph[-1])+len(p)<22: ph[-1]+=' '+p
            else: ph.append(p)
        u=lt/l['d'];T=sum(map(len,ph));cum=0;cur=ph[-1]
        for p in ph:
            cum+=len(p)
            if u<cum/T: cur=p;break
        q=C.get(k); f=font(64,'Black'); ls=wrap(cur,f,1650)
        if len(ls)==2: b=wrap(cur,f,f.measureText(cur)*.56); ls=b if len(b)==2 else ls
        for i,x in enumerate(ls):
            y=1032-(len(ls)-1-i)*78; w=f.measureText(x); c.drawString(x,960-w/2,y,f,P(INK,1,20)); c.drawString(x,960-w/2,y,f,P({'#ff8a70':'#ffc4b5','#f6bd3b':'#ffe07a','#6fa8ff':'#b5d2ff','#7fe0b8':'#b9f5dc'}[q['c']] if q else '#ffffff'))
    c.drawRect(skia.Rect.MakeXYWH(0,1070,W*t/END,10),P('#ff4f3f'))
    ct=t-next(x['s'] for x in L if x['ch']==l['ch'])
    if l['ch'][0] and ct<2.2 and s not in('vote','mb','tf'): g=min(1,ct/.2,(2.2-ct)/.2); w=font(48,'Black').measureText(l['ch'][1])+80; rr(c,960-w/2,24-90*(1-g),w,84,42,P(INK)); text(c,l['ch'][1],960,84-90*(1-g),48,'#ffe14a','Black')
A={}
def amp(l,lt):
    if l['who']=='N': return 0
    if l['i'] not in A: A[l['i']]=sf.read(f"w/{l['i']:03}.wav")
    x,sr=A[l['i']];i=int(lt*sr);s=x[max(0,i):i+1800];return float(np.sqrt(np.mean(s**2))*5) if len(s) else 0
def draw(c,t):
    i=max([j for j,l in enumerate(L) if l['s']<=t] or [0]);l=L[i];t=max(t,l['s']);frame(c,t,l,None,amp(l,t-l['s']))
if __name__=='__main__':
    buf=np.zeros((H,W,4),'u1');S=skia.Surface(buf)
    if sys.argv[1]=='still':
        from PIL import Image
        xs=sys.argv[3:]; m=Image.new('RGB',(1920,360*math.ceil(len(xs)/3)))
        for n,x in enumerate(xs): i,u=map(float,x.split(':'));l=L[int(i)];draw(S.getCanvas(),l['s']+u*(l['e']-l['s']));im=buf[:,:,:3].copy() if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else buf[:,:,2::-1].copy();m.paste(Image.fromarray(im).resize((640,360)),(n%3*640,n//3*360))
        m.save(sys.argv[2])
    else:
        k,N=int(sys.argv[2]),int(sys.argv[3]);T=int(END*FPS);a,b=T*k//N,T*(k+1)//N
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgba' if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else 'bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-g','48',f'p{k}.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b): draw(S.getCanvas(),f/FPS);p.stdin.write(buf.tobytes())
        p.stdin.close();p.wait()
