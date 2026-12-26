# от папката на филма: python3 ../stress_check.py [id...] : какво чува моделът (2 пъти) спрямо знака в lines.py; печата само разминаванията
import sys,re;sys.path[:0]=['.']
import os,base64,requests
# СПРЯНО 26.12: всяко пускане прави по 2 платени заявки на реплика към „мислещ“ модел, а и бърка. Ударенията ги решава ухото на Ясен.
if not os.environ.get('STRESS_OK'): sys.exit('stress_check е спрян (харчи кредит). Само ако Ясен изрично го поиска: STRESS_OK=1')
def ask(f,q):
    b={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/wav","data":base64.b64encode(open(f,'rb').read()).decode()}},{"text":q}]}]}
    return requests.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key="+os.environ["GEMINI_API_KEY"],json=b,timeout=200).json()["candidates"][0]["content"]["parts"][0]["text"].strip()
from lines import LINES
from concurrent.futures import ThreadPoolExecutor as E
V='аъоуеиюя'
def words(t):
    o=[]
    for w in re.findall(r'[А-Яа-яѝ\u0301\u0300]+',t):
        if '\u0301' in w or '\u0300' in w:
            i=min(w.index(c) for c in '\u0301\u0300' if c in w)-1;p=re.sub('[\u0301\u0300]','',w);n=sum(c.lower() in V for c in p[:i+1])
            if (p.lower(),n) not in o:o.append((p.lower(),n))
    return o
def go(k,t):
    ws=words(t);r=[]
    if not ws:return k,[]
    for _ in(1,2):
        try:a=ask(f'audio/{k}.wav','Запиши фонетично как чуваш думите: '+', '.join(w for w,_ in ws)+'. На всяка дума само силната/удължената гласна с главна буква, останалото с малки. Слушай записа, не отговаряй по речник. Само думите, със запетаи, в същия ред.')
        except Exception as e:a=''
        r.append([x.strip(' .*\n') for x in a.split(',')])
    bad=[]
    for j,(w,n) in enumerate(ws):
        h=[x[j] if j<len(x) else '?' for x in r]
        def pos(x):
            c=0
            for ch in x:
                if ch.lower() in V:
                    c+=1
                    if ch!=ch.lower():return c
            return 0
        if any(pos(x)!=n for x in h):bad.append((w,n,h))
    return k,bad
ids=sys.argv[1:]
with E(4) as e:
    for k,b in e.map(lambda l:go(*l),[(k,t) for k,t,_ in LINES if not ids or k in ids]):print(k,b or 'ок',flush=True)
