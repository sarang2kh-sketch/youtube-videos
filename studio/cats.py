# 묘한상사 고양이 그리기. 실행하면 출연진 그림 cast.png를 만든다(L.json이 있는 작업 폴더에서)
from case import *
K=dict(boss=dict(f='#fffaf2',s='#e9dccb',e='#f7b7b0',eye='closed'),mask=dict(f='#fffaf2',s='#e3d3c0',e='#7a5236',eye='#e0a92e',m='#8a5f3f'),seer=dict(f='#fffaf2',s='#e9dccb',e='#f7b7b0',eye='half'),
 cheese=dict(f='#f6b25a',s='#dd8f35',e='#f7b7b0',eye='#5b8f3c'),copy=dict(f='#ffffff',s='#e4e6ee',e='#f9c4c4',eye='#5aa9e6'),cali=dict(f='#c9cdd6',s='#a3a9b6',e='#f7b7b0',eye='#5b8f3c'),cloud=dict(f='#666d7d',s='#4c5261',e='#a98d96',eye='#f2c94c'))
def cat(c,x,y,s,k,t=0,mood='calm',rot=0,kid=0):
    q=K[k]; c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s); dark=k=='cloud'
    body=path(('moveTo',-120,110),('cubicTo',-150,260,-150,340,-120,360),('lineTo',120,360),('cubicTo',150,340,150,260,120,110),('close',))
    tail=path(('moveTo',110,330),('cubicTo',230,340,250,230,200,170+12*math.sin(t*2)))
    head=path(('moveTo',0,-120),('cubicTo',130,-122,192,-50,186,36),('cubicTo',180,130,90,158,0,158),('cubicTo',-90,158,-180,130,-186,36),('cubicTo',-192,-50,-130,-122,0,-120),('close',))
    ear=[path(('moveTo',g*172,-30),('lineTo',g*168,-196),('quadTo',g*150,-212,g*132,-196),('lineTo',g*40,-112),('close',)) for g in(-1,1)]
    for st in(1,0):
        p=(lambda h:P(INK,1,24) if st else P(h)); c.drawPath(tail,P(INK,1,58) if st else P(q['m'] if 'm' in q else q['f'],1,34)); c.drawPath(body,p(q['f'])); [c.drawPath(e,p(q.get('m',q['f']))) for e in ear]; c.drawPath(head,p(q['f']))
    for g in(-1,1): c.drawPath(path(('moveTo',g*146,-60),('lineTo',g*146,-160),('lineTo',g*76,-96),('close',)),P(q['e']))
    c.save();c.clipPath(body,True);c.drawOval(skia.Rect.MakeXYWH(60,120,160,280),P(q['s']))
    if k=='cali': c.drawCircle(-90,250,70,P('#e9a25a'));c.drawCircle(70,330,60,P('#fffaf2'))
    if k=='cheese': [c.drawLine(-150,200+i*52,-70,212+i*52,P(q['s'],1,20)) for i in range(3)]
    c.restore();c.save();c.clipPath(head,True);c.drawOval(skia.Rect.MakeXYWH(120,-60,150,240),P(q['s']))
    if k=='mask': c.drawPath(path(('moveTo',-220,-140),('lineTo',220,-140),('lineTo',220,40),('cubicTo',150,80,60,60,0,-40),('cubicTo',-60,60,-150,80,-220,40),('close',)),P(q['m']))
    if k=='cali': c.drawCircle(-120,-70,96,P('#e9a25a'));c.drawCircle(125,-80,80,P('#6d6a72'));c.drawOval(skia.Rect.MakeXYWH(-70,30,140,130),P('#fffaf2'))
    if k=='cheese':
        for i in(-1,0,1): c.drawLine(i*38,-128,i*30,-72,P(q['s'],1,18))
        for g in(-1,1): c.drawLine(g*190,30,g*140,36,P(q['s'],1,16));c.drawLine(g*190,70,g*146,70,P(q['s'],1,16))
        c.drawOval(skia.Rect.MakeXYWH(-64,40,128,120),P('#fff3dc'))
    c.restore(); line='#16181f' if dark else INK
    for g in(-1,1):
        ex=g*74
        if q['eye']=='closed' or mood=='sleep': c.drawPath(path(('moveTo',ex-34,20),('quadTo',ex,44,ex+34,20)),P(line,1,11))
        else:
            r=46 if kid else 40; c.drawCircle(ex,18,r,P('#ffffff'));c.drawCircle(ex,18,r,P(line,1,8));h='#5aa9e6' if q['eye']=='half' else q['eye'];c.drawCircle(ex,20,r-9,P(h));c.drawOval(skia.Rect.MakeXYWH(ex-14,20-22,28,44),P('#15131a'));c.drawCircle(ex+9,8,9,P('#ffffff'))
            if q['eye']=='half': c.save();c.clipRect(skia.Rect.MakeXYWH(ex-60,-40,120,56));c.drawCircle(ex,18,r+7,P(q['f']));c.restore();c.drawLine(ex-44,16,ex+44,16,P(line,1,10))
            if mood=='angry': c.drawLine(ex+g*44,-50,ex-g*34,-24,P(line,1,13))
            if mood=='sad': c.drawLine(ex+g*40,-30,ex-g*30,-52,P(line,1,11))
        c.drawCircle(g*128,76,22,P('#ff8f86',.5)); [c.drawLine(g*120,92+j*16,g*206,84+j*26,P(line,.55,5)) for j in(0,1)]
    c.drawPath(path(('moveTo',-15,62),('lineTo',15,62),('lineTo',0,80),('close',)),P('#f08a94',1)); c.drawPath(path(('moveTo',-15,62),('lineTo',15,62),('lineTo',0,80),('close',)),P('#f08a94',1,6))
    if mood=='shock': c.drawOval(skia.Rect.MakeXYWH(-16,92,32,40),P('#7a2430'))
    elif mood in('sad','angry'): c.drawPath(path(('moveTo',-28,118),('quadTo',0,92,28,118)),P(line,1,9))
    else: c.drawPath(path(('moveTo',-34,92),('quadTo',-16,114,0,90),('quadTo',16,114,34,92)),P(line,1,9))
    [c.drawOval(skia.Rect.MakeXYWH(g*52-36,322,72,46),P(q['f'])) or c.drawOval(skia.Rect.MakeXYWH(g*52-36,322,72,46),P(line,1,8)) for g in(-1,1)]
    if k in('boss','mask','cali'):
        h={'boss':'#c0392b','mask':'#26304a','cali':'#2fae78'}[k]; c.drawPath(path(('moveTo',-22,162),('lineTo',22,162),('lineTo',12,188),('lineTo',26,270),('lineTo',0,300),('lineTo',-26,270),('lineTo',-12,188),('close',)),P(h)); c.drawPath(path(('moveTo',-22,162),('lineTo',22,162),('lineTo',12,188),('lineTo',26,270),('lineTo',0,300),('lineTo',-26,270),('lineTo',-12,188),('close',)),P(INK,1,8))
    if k=='seer': w=path(('moveTo',-118,168),('quadTo',0,212,118,168),('lineTo',140,322),('lineTo',-140,322),('close',)); c.drawPath(w,P('#d8352b'));c.drawPath(w,P(INK,1,10));c.drawCircle(0,240,22,P('#ffe14a'))
    if k in('cheese','copy','cloud'): c.drawPath(path(('moveTo',-60,160),('lineTo',0,236),('lineTo',60,160)),P('#3d6bff',1,10)); rr(c,-38,232,76,54,8,P('#ffffff')); rr(c,-38,232,76,54,8,P(INK,1,7)); rr(c,-24,250,48,8,4,P('#3d6bff'))
    c.restore()
def nm(c,x,y,a,b): f=font(40,'Black');w=max(f.measureText(a),font(27,'Black').measureText(b))+44; rr(c,x-w/2,y,w,98,18,P(INK)); text(c,a,x,y+44,40,'#ffe14a','Black'); text(c,b,x,y+82,27,'#ffffff','Black')
if __name__=='__main__':
    from PIL import Image
    b=np.zeros((H,W,4),'u1');S=skia.Surface(b);c=S.getCanvas()
    c.drawPaint(grad([(0,0),(0,1080)],['#f7e3c3','#f0cf9f'])); [c.drawRect(skia.Rect.MakeXYWH(i*160,0,80,760),P('#ffffff',.16)) for i in range(12)]; c.drawRect(skia.Rect.MakeXYWH(0,900,1920,180),P('#b9835a')); c.drawRect(skia.Rect.MakeXYWH(0,900,1920,14),P('#8f6040'))
    rr(c,560,34,800,176,26,P('#26222b')); rr(c,560,34,800,176,26,P('#8f6040',1,12)); text(c,'묘한상사',960,142,112,'#ffffff','Black'); text(c,'일은 안 하는데 굴러가는 고양이 회사',960,190,34,'#ffe14a','Black')
    cat(c,300,400,.82,'boss',0);cat(c,740,400,.82,'mask',1,'angry');cat(c,1180,400,.82,'cali',2,kid=1);cat(c,1620,400,.82,'seer',1)
    for x,a,d in((300,'백 회장','눈 감고 결재'),(740,'복면 실장','원래 이렇게 생김'),(1180,'삼색 팀장','뭐든 제일 먼저'),(1620,'천막 도사','답은 늘 "자라"')): nm(c,x,646,a,d)
    for x,k,m,a,d in((330,'cheese','sad','치즈 인턴','항상 억울함'),(800,'copy','calm','',''),(1060,'copy','calm','',''),(1560,'cloud','shock','먹구름 대리','"큰일 났다!"')):
        cat(c,x,838,.46,k,x,m,kid=1)
        if a: nm(c,x+230 if x<500 else x+235,862,a,d)
    nm(c,930,980,'복붙즈','똑같아서 출석 체크 불가')
    a=b[:,:,:3] if skia.kN32_ColorType==skia.kRGBA_8888_ColorType else b[:,:,2::-1]; Image.fromarray(a.copy()).save('cast.png')
