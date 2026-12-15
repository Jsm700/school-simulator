import wave,json,numpy as np,glob,sys,importlib.util,os
D=sys.argv[1]; full=sys.argv[2]; starts=json.load(open(sys.argv[3]))
spec=importlib.util.spec_from_file_location("l",os.path.join(D,"lines.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
w=wave.open(full); SR=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)
fr=SR//50; n=len(x)//fr; e=np.array([np.sqrt((x[i*fr:(i+1)*fr].astype(float)**2).mean()) for i in range(n)])
q=e<max(150,np.percentile(e,20)*1.5)
sil=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        if (j-i)*0.02>=0.2: sil.append(((i+j)/2*0.02,(j-i)*0.02))
        i=j
    else: i+=1
ids=[l for l,_,_ in m.LINES]; cuts=[0.0]
for lid in ids[1:]:
    s=starts[lid]; c=[z for z in sil if abs(z[0]-s)<2.0 and z[0]>cuts[-1]+0.5]
    best=min(c,key=lambda z:abs(z[0]-s)-0.5*z[1]) if c else (s,0)
    cuts.append(best[0]); print(lid,'оценка',s,'→',round(best[0],2),'(тишина',round(best[1],2),')')
cuts.append(len(x)/SR)
os.makedirs(os.path.join(D,"audio_new"),exist_ok=True)
for k,lid in enumerate(ids):
    seg=x[int(cuts[k]*SR):int(cuts[k+1]*SR)]; idx=np.where(np.abs(seg)>300)[0]
    if len(idx): seg=seg[max(0,idx[0]-int(0.1*SR)):idx[-1]+int(0.2*SR)]
    o=wave.open(os.path.join(D,"audio_new",lid+".wav"),"wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes(seg.tobytes()); o.close()
