# python3 starts_lines.py <папка> <пълен.wav> → <папка>/starts.json (началата на репликите по gemini-3.8-flash)
import base64,json,urllib.request,os,importlib.util,sys
D,F=sys.argv[1],sys.argv[2]
spec=importlib.util.spec_from_file_location("l",os.path.join(D,"lines.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
b=base64.b64encode(open(F,"rb").read()).decode()
lst="\n".join(f"{lid}: {t[:70]}…" for lid,t,_ in m.LINES)
q=f"В записа учителка чете тези абзаци подред:\n{lst}\n\nЗа всеки абзац дай точното време (в секунди, с два знака след запетаята), в което започва ПЪРВАТА му дума (внимавай: абзацът често започва с кратко изречение като „Пример.“ или „Сега ти.“). Отговори само с JSON обект {{\"a1\": 0.0, ...}}."
body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/wav","data":b}},{"text":q}]}],"generationConfig":{"responseMimeType":"application/json"}}
r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key="+os.environ["GEMINI_API_KEY"],json.dumps(body).encode(),{"Content-Type":"application/json"})
t=json.load(urllib.request.urlopen(r,timeout=300))["candidates"][0]["content"]["parts"][0]["text"]
json.loads(t); open(os.path.join(D,"starts.json"),"w").write(t); print(t)
