import base64,json,urllib.request,os,difflib,importlib.util,re,sys
D=sys.argv[1]; A=sys.argv[2]
spec=importlib.util.spec_from_file_location("l",os.path.join(D,"lines.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
norm=lambda s: re.sub(r'[^а-яa-z0-9 ]','',s.lower().replace('ѝ','и').replace('ѐ','е').replace('̀','').replace('́',''))
from concurrent.futures import ThreadPoolExecutor
USE=[]
def tr(item):
    lid,t,_=item
    b=base64.b64encode(open(os.path.join(D,A,lid+".wav"),"rb").read()).decode()
    body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/wav","data":b}},{"text":"Транскрибирай дословно записа на български, с числата и латинските букви с думи, без коментари."}]}],"generationConfig":{"thinkingConfig":{"thinkingLevel":"low"}}}
    r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key="+os.environ["GEMINI_API_KEY"],json.dumps(body).encode(),{"Content-Type":"application/json"})
    j=json.load(urllib.request.urlopen(r)); u=j.get("usageMetadata",{}); USE.append((u.get("promptTokenCount",0),u.get("candidatesTokenCount",0)+u.get("thoughtsTokenCount",0)))
    h=j["candidates"][0]["content"].get("parts",[{"text":"(празно)"}])[0]["text"].strip()
    return lid, round(difflib.SequenceMatcher(None,norm(t),norm(h)).ratio(),2), h
with ThreadPoolExecutor(2) as ex:
    for lid,sc,h in ex.map(tr,m.LINES): print(lid,sc,'|',h[:50],'…',h[-45:])

print("заявки",len(USE),"токени вход/изход",sum(a for a,_ in USE),sum(b for _,b in USE))
