# Поправка на отделни реплики с 3.8 Flash-Lite (ниска температура, фиксиран seed), без да се пипа останалият запис.
# python3 fix_lines.py <папка> <id> [<id> ...]   → старите WAV в <папка>/audio_prev/, новите в <папка>/audio/ (с изравнена сила)
import base64,os,sys,requests,importlib.util,wave,numpy as np,shutil
D=sys.argv[1]; IDS=sys.argv[2:]
spec=importlib.util.spec_from_file_location("l",os.path.join(D,"lines.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
L={k:t for k,t,_ in m.LINES}
STY=getattr(m,"STYLE38","warm, calm female teacher explaining to a 12-year-old, clear and unhurried, steady pitch and volume; natural Bulgarian; a pause of about one second between paragraphs")
MODEL=os.environ.get("TTS_MODEL","gemini-3.8-flash-lite-tts"); KEY=os.environ["GEMINI_API_KEY"]
SEED=int(os.environ.get("TTS_SEED","7")); TEMP=float(os.environ.get("TTS_TEMP","0.3"))
def load(f):
    w=wave.open(f); return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)
def level(y):
    fr=480; e=np.array([np.sqrt((y[i:i+fr]**2).mean()) for i in range(0,len(y)-fr,fr)]); return np.median(e[e>1200]) if (e>1200).any() else 1
ref=np.median([level(load(os.path.join(D,"audio",k+".wav"))[1]) for k in L if k not in IDS])
os.makedirs(os.path.join(D,"audio_prev"),exist_ok=True)
for lid in IDS:
    body={"contents":[{"role":"user","parts":[{"text":L[lid],"speechMetadata":{"style":STY}}]}],
          "generationConfig":{"responseModalities":["AUDIO"],"temperature":TEMP,"seed":SEED,"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":"Achernar"}}}}}
    r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={KEY}",json=body,timeout=200)
    if r.status_code!=200: print(lid,r.status_code,r.text[:200]); continue
    tmp="/tmp/_fix.wav"; open(tmp,"wb").write(base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]))
    sr,y=load(tmp); idx=np.where(np.abs(y)>500)[0]; y=y[max(0,idx[0]-int(0.08*sr)):idx[-1]+int(0.15*sr)]
    y=np.clip(y*ref/level(y),-32000,32000)
    out=os.path.join(D,"audio",lid+".wav"); shutil.copy(out,os.path.join(D,"audio_prev",lid+".wav"))
    o=wave.open(out,"wb"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(y.astype(np.int16).tobytes()); o.close()
    print(lid,round(len(y)/sr,1),"s")
