# Скъсява прекалено дългите паузи в репликите (>MAX s → MAX s) и подрязва тишината в началото/края.
# python3 tighten_audio.py <папка> [MAX=0.55]
import wave,glob,os,sys,numpy as np
D=sys.argv[1]; MAX=float(sys.argv[2]) if len(sys.argv)>2 else 0.55
for f in sorted(glob.glob(os.path.join(D,"audio","*.wav"))):
    if "_all" in f: continue
    w=wave.open(f); sr=w.getframerate(); y=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)
    fr=sr//50; n=len(y)//fr; e=np.array([np.sqrt((y[i*fr:(i+1)*fr].astype(float)**2).mean()) for i in range(n)]); q=e<350
    keep=[]; i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            L=j-i; lim=int((0.08 if i==0 else 0.15 if j==n else MAX)*50)
            if L>lim:
                a=i+(L-lim)//2 if 0<i and j<n else (j-lim if i==0 else i)
                keep.append((a,a+lim))
            else: keep.append((i,j))
            i=j
        else:
            j=i
            while j<n and not q[j]: j+=1
            keep.append((i,j)); i=j
    z=np.concatenate([y[a*fr:b*fr] for a,b in keep])
    if len(z)<len(y): 
        o=wave.open(f,"wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(z.tobytes()); o.close()
        print(os.path.basename(f), round(len(y)/sr,1),"→",round(len(z)/sr,1))
