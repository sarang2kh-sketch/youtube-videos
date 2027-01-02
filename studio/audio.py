import json,numpy as np,soundfile as sf
L=json.load(open('L.json'));SR=44100;END=L[-1]['e'];N=int((END+.1)*SR);v=np.zeros(N,'f4');m=np.zeros(N,'f4');fx=np.zeros(N,'f4');R=np.random.RandomState(2)
def add(b,x,t,g=1):
    i=max(0,int(t*SR));x=x[:max(0,N-i)];b[i:i+len(x)]+=x*g
for l in L: add(v,sf.read(f"w/{l['i']:03}.wav",dtype='float32')[0],l['s'])
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda n:440*2**((n-69)/12)
def piz(n,d=.35): t=T(d);f=hz(n);return (np.sin(6.2832*f*t)+.5*np.sin(12.566*f*t)*np.exp(-t*8)+.2*np.sin(18.85*f*t)*np.exp(-t*14))*np.exp(-t*11)*np.minimum(1,t/.003)
def noi(d,lo,hi):
    x=R.randn(int(d*SR));X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X[(f<lo)|(f>hi)]=0;x=np.fft.irfft(X,len(x));return x/np.abs(x).max()
hat=noi(.05,6000,14000)*np.exp(-T(.05)*80);snap=noi(.12,900,5000)*np.exp(-T(.12)*40);k_=T(.18);kick=np.sin(6.2832*(55*k_+2*(1-np.exp(-k_*40))))*np.exp(-k_*18)
FUN=[(48,(64,67,72)),(45,(64,69,72)),(50,(65,69,74)),(43,(62,67,71))];SNK=[(45,(60,64,69)),(44,(60,64,68)),(43,(59,64,67)),(40,(56,59,64))];SAD=[(41,(60,65,69)),(43,(59,62,67)),(45,(60,64,69)),(36,(55,60,64))]
t=0;b=0
while t<END:
    l=next((x for x in L if x['e']>t),L[-1]);c=l['ch'][0];md='snk' if l['a'].get('bgm')=='snk' or l['sc']=='intr' or 'rew' in l['a'] else 'sad' if l['a'].get('bgm')=='sad' else 'fun';B=60/(112 if md!='sad' else 84);root,ch=dict(fun=FUN,snk=SNK,sad=SAD)[md][(b//4)%4];q=b%4
    if md=='sad': add(m,piz(ch[q%3],1.2),t,.7); q==0 and add(m,piz(root,1.2),t,.8)
    else:
        add(m,piz(root if q%2==0 else root+7,.5),t,1.0);[add(m,piz(n,.25),t+B*.5,.33) for n in ch];add(m,piz(ch[(b*2)%3]+12,.25),t+(B*.66 if md=='fun' else B*.75),.4 if md=='fun' else .2)
        add(m,kick,t,.6 if q%2==0 else 0);add(m,snap,t,.35 if q%2 and md=='fun' else .12);add(m,hat,t+B*.66,.25)
    t+=B;b+=1
x=T(.35);boing=np.sin(6.2832*(260*x+110/9*(1-np.cos(9*6.2832*x))/6.28))*np.exp(-x*9)
x=T(.5);ding=(np.sin(6.2832*1320*x)+.5*np.sin(6.2832*1980*x))*np.exp(-x*8)
x=T(.9);hit=np.sin(6.2832*(46*x+2.5*(1-np.exp(-x*28))))*np.exp(-x*5)+.35*noi(.9,150,2500)*np.exp(-x*18)
x=T(.5);buzz=np.sign(np.sin(6.2832*150*x))*np.minimum(1,(.5-x)*20)*.4
x=T(.12);pop=np.sin(6.2832*(480*x+1800*x*x))*np.exp(-x*22)
wh=noi(.3,500,4000)*np.sin(np.pi*T(.3)/.3)**2
scr=noi(.4,600,5000)*np.sin(6.2832*11*T(.4))*np.exp(-T(.4)*3)
def brass(f0,f1,d): x=T(d);f=np.linspace(f0,f1,len(x))*(1+.012*np.sin(6.2832*6*x));p=np.cumsum(f)/SR*6.2832;return sum(np.sin(p*h)/h for h in range(1,7))*np.minimum(1,x/.03)*np.minimum(1,(d-x)/.08)*.4
trom=np.concatenate([brass(233,233,.3),brass(220,220,.3),brass(207,207,.3),brass(196,170,.9)])
rim=np.zeros(int(.9*SR));[rim.__setitem__(slice(int(o*SR),int(o*SR)+len(s)),s*g) for o,s,g in((0,snap,1),(.14,snap,.9),(.3,noi(.5,4000,14000)*np.exp(-T(.5)*9),.8))]
p=None
for l in L:
    s,a,t,i=l['sc'],l['a'],l['s'],l['i'];e=t+l['d']
    if not p or p['sc']!=s: add(fx,wh,t-.12,.10)
    if 'pop' in a and 'fx' not in a: add(fx,boing,t+.2,.16)
    if 'tag' in a and l['who']=='N': add(fx,ding,t+.05,.12)
    if 'hit' in a: add(fx,hit,t+float(a['hit']),.30)
    if 'ding' in a: add(fx,ding,t+float(a['ding']),.16)
    if 'pour' in a: add(fx,noi(l['d'],700,3500)*(.6+.4*np.sin(6.2832*9*T(l['d'])))*np.minimum(1,T(l['d'])/.2),t,.10)
    if s=='big': add(fx,hit,t+.03,.34)
    if s=='mb': add(fx,pop,t,.25)
    if s=='box' and int(a['n']): [add(fx,ding,t+.2+k*(.55 if 'rew' not in a else .1),.10) for k in range(int(a['n']))]
    if s=='box' and 'rule' in a: [add(fx,pop,t+.7+k*.5,.2) for k in range(4)]
    if 'rew' in a: add(fx,scr,t,.22)
    if s=='vote' and l['pause']>=1: n=int(l['pause']*16);[add(fx,snap,e+k/16,.10+.12*k/n) for k in range(n)];add(fx,ding,e+l['pause'],.25)
    if s=='clue': add(fx,hit,t+.1,.2);add(fx,hit,t+.6,.2);add(fx,buzz,t+1.5,.30)
    if a.get('fx')=='trom': add(fx,trom,e+.02,.13)
    if a.get('fx')=='rim': add(fx,rim,e+.03,.22)
    if s=='domino': [add(fx,hit,t+q*l['d']/6.6+.4,.16) for q in(.2,1.7,3.6,5.3)]
    p=l
k=int(.2*SR);cs=np.cumsum(np.concatenate([np.zeros(k),v**2,np.zeros(k)]));env=np.sqrt(np.maximum(0,(cs[2*k:]-cs[:-2*k])/(2*k)))[:N];duck=np.ones(N);duck[:len(env)]-=.55*np.clip(env/.06,0,1)
m*=.05/np.sqrt(np.mean(m**2));f=np.ones(N);z=int(2.5*SR);f[-z:]=np.linspace(1,0,z);sf.write('mix.wav',np.tanh((v+m*duck*f+fx)*1.05)*.95,SR);print('ok')
