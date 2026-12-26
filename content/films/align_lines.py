# Надеждно рязане на пълния запис на реплики: за всяка граница пробва тишините около очакваното място
# и транскрибира 3 s след тях — избира тази, след която започват първите думи на следващата реплика.
# python3 align_lines.py <папка> <пълен.wav>  → <папка>/starts.json и <папка>/audio_new/<id>.wav
import wave,json,numpy as np,sys,os,io,base64,urllib.request,importlib.util,re,difflib,subprocess
D,F=sys.argv[1],sys.argv[2]
spec=importlib.util.spec_from_file_location("l",os.path.join(D,"lines.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
w=wave.open(F); SR=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16); T=len(x)/SR
fr=SR//50; n=len(x)//fr; e=np.array([np.sqrt((x[i*fr:(i+1)*fr].astype(float)**2).mean()) for i in range(n)])
q=e<max(150,np.percentile(e,20)*1.5); sil=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        if (j-i)*0.02>=0.18: sil.append(((i+j)/2*0.02,(j-i)*0.02))
        i=j
    else: i+=1
norm=lambda s: re.sub(r'[^а-я ]','',s.lower().replace('ѝ','и').replace('ѐ','е').replace('̀','').replace('́','')).split()
USE=[]
def head(t0):
    seg=x[int(t0*SR):int(min(T,t0+3.2)*SR)]; bio=io.BytesIO(); o=wave.open(bio,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes(seg.tobytes()); o.close()
    body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/wav","data":base64.b64encode(bio.getvalue()).decode()}},{"text":"Транскрибирай дословно на български, числата с думи, без коментари."}]}],"generationConfig":{"thinkingConfig":{"thinkingLevel":"low"}}}
    r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key="+os.environ["GEMINI_API_KEY"],json.dumps(body).encode(),{"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r,timeout=120)); u=j.get("usageMetadata",{}); USE.append((u.get("promptTokenCount",0),u.get("candidatesTokenCount",0)+u.get("thoughtsTokenCount",0))); c=j["candidates"][0]
    return c.get("content",{}).get("parts",[{"text":""}])[0].get("text","")
L=m.LINES; chars=[len(t) for _,t,_ in L]; rate=T/sum(chars); cuts=[0.0]; starts={L[0][0]:0.0}
for k in range(1,len(L)):
    lid,txt,_=L[k]; exp=cuts[-1]+chars[k-1]*rate
    want=norm(txt)[:3]
    cand=sorted([s for s in sil if cuts[-1]+1.0<s[0]<min(T-1,exp+12) and s[0]>exp-12],key=lambda s:abs(s[0]-exp)-0.8*s[1])
    pick=None
    for s in cand[:6]:
        got=norm(head(s[0]))[:3]
        sc=difflib.SequenceMatcher(None,' '.join(want),' '.join(got)).ratio()
        if sc>0.75: pick=s; break
    if not pick: pick=cand[0]; print(lid,"⚠ без съвпадение, взимам",round(pick[0],2))
    cuts.append(pick[0]); starts[lid]=round(pick[0],2); print(lid,round(exp,1),'→',round(pick[0],2))
json.dump(starts,open(os.path.join(D,"starts.json"),"w"))
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),"cut_lines.py"),D,F,os.path.join(D,"starts.json")],stdout=subprocess.DEVNULL,check=True)

print("заявки",len(USE),"токени вход/изход",sum(a for a,_ in USE),sum(b for _,b in USE))
