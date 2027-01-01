import json,sherpa_onnx as s,soundfile as sf,re,difflib
D=__import__('os').path.expanduser('~/.studio/sv/')
r=s.OfflineRecognizer.from_sense_voice(model=D+'model.int8.onnx',tokens=D+'tokens.txt',language='ko',use_itn=False,num_threads=4)
n=lambda x:re.sub(r'[^가-힣]','',x)
T=0
for l in json.load(open('L.json')):
    x,sr=sf.read(f"w/{l['i']:03}.wav",dtype='float32'); t=r.create_stream(); t.accept_waveform(sr,x); r.decode_stream(t)
    a,b=n(l['sp']),n(t.result.text); q=difflib.SequenceMatcher(None,a,b).ratio(); T+=q
    if q<.86: print(l['i'],l['who'],round(q,2),'|',l['sp'],'=>',t.result.text)
print('avg',T/len(json.load(open('L.json'))))
