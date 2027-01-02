import sys,json,re,numpy as np,soundfile as sf
from concurrent.futures import ProcessPoolExecutor as P
D=__import__('os').path.expanduser('~/.studio/st/'); SID=dict(N=6,S=1,J=8,D=9,H=3,B=7,M=5,A=7,E=8,K=9,G=9)
def parse():
    L=[];ch=None
    for l in open('script.txt'):
        l=l.rstrip('\n')
        if not l or l[0]=='#': continue
        if l[0]=='@': a,b=l[1:].split('|'); ch=(int(a),b); continue
        who,sc,rest=l.split('|',2); pause=.0
        m=re.search(r'(?<!\|)\|([\d.]+)$',rest)
        if m: pause=float(m[1]); rest=rest[:m.start()]
        cap,_,sp=rest.partition('||'); p=sc.split(); 
        L.append(dict(i=len(L),who=who,sc=p[0],a=dict(x.split('=',1) for x in p[1:]),cap=cap,sp=sp or cap,pause=pause,ch=ch))
    return L
_t=None
def gen(l):
    global _t
    import sherpa_onnx as s
    if _t is None:
        m=s.OfflineTtsSupertonicModelConfig(duration_predictor=D+'duration_predictor.int8.onnx',text_encoder=D+'text_encoder.int8.onnx',vector_estimator=D+'vector_estimator.int8.onnx',vocoder=D+'vocoder.int8.onnx',tts_json=D+'tts.json',unicode_indexer=D+'unicode_indexer.bin',voice_style=D+'voice.bin')
        _t=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=m,num_threads=1)))
    g=s.GenerationConfig(); g.sid=SID[l['who']]; g.speed=1.22 if l["who"]!="H" else 1.14; g.num_steps=10; g.extra={'lang':'ko'}
    
    for _ in range(6):   # 아주 짧은 대사는 가끔 무음으로 나온다: 다시 뽑기
        o=_t.generate(l['sp'],g); x=np.array(o.samples,dtype='f4'); k=np.where(np.abs(x)>.01)[0]
        if len(k): break
    else: raise SystemExit('무음: '+l['sp'])
    x=x[max(0,k[0]-1500):k[-1]+4000]
    r=np.sqrt(np.mean(x[np.abs(x)>.02]**2)); x=np.clip(x*.13/r,-.95,.95); sf.write(f"w/{l['i']:03}.wav",x,o.sample_rate); return len(x)/o.sample_rate
if __name__=='__main__':
    __import__('os').makedirs('w',exist_ok=True); L=parse()
    with P(4) as p: d=list(p.map(gen,L))
    t=.4; pc=None
    for l,x in zip(L,d):
        if l['ch'][0]!=pc: t+=.4 if pc is not None else 0; pc=l['ch'][0]
        l['s']=t; l['d']=x; t+=x+.13+l['pause']; l['e']=t
    for a,b in zip(L,L[1:]): a['e']=b['s']
    L[-1]['e']+=1; json.dump(L,open('L.json','w'),ensure_ascii=False); print(len(L),round(L[-1]['e']/60,2),'min', min(d),max(d))
