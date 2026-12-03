import json, itertools, re
d=json.load(open('s4.json')); bad=0
num=lambda s:int(re.sub(r'[\s ]','',s).replace('−','-'))
def borrows(a,b):
    c=0;br=0
    while a or b:
        x=a%10-br-b%10
        if x<0: c+=1;br=1
        else: br=0
        a//=10;b//=10
    return c
for c in d['col']:
    if c['a']-c['b']!=c['r']: bad+=1
    n=borrows(c['a'],c['b'])
    if (c['lv']==1 and n!=1) or (c['lv']==2 and n<2): bad+=1;print('borrows',c['text'],n)
    r=int(''.join(str(x['res']) for x in reversed(c['cols'])))
    if r!=c['r']: bad+=1;print('cols',c['text'])
    for x in c['cols']:
        m=re.findall(r'(\d+) − (\d+) = (\d+)\.$',x['hint'])
        if not m or int(m[0][0])-int(m[0][1])!=int(m[0][2]) or int(m[0][2])!=x['res'] or int(m[0][1])!=x['bot']: bad+=1;print('hint',c['text'],x)
for h in d['hid']:
    L=h['L'];A,B,R=h['A'][:],h['B'][:],h['R'][:]
    rows={'a':A,'b':B,'r':R}
    lb=len(str(h['b']));lr=len(str(h['r']))
    sols=0
    for combo in itertools.product(range(10),repeat=len(h['hide'])):
        a2,b2,r2=A[:],B[:],R[:];rr={'a':a2,'b':b2,'r':r2}
        for v,x in zip(combo,h['hide']): rr[x['row']][x['col']]=v
        av=int(''.join(map(str,a2)));bv=int(''.join(map(str,b2)));rv=int(''.join(map(str,r2)))
        if av-bv==rv: sols+=1
    if sols!=1: bad+=1;print('hidden sols',sols,h)
    for x in h['hide']:
        if (x['row']=='a' and x['col']==0) or (x['row']=='b' and x['col']<=L-lb) or (x['row']=='r' and x['col']<=L-lr): bad+=1;print('leading',h)
    if len({x['col'] for x in h['hide']})!=len(h['hide']): bad+=1
for u in d['unk']:
    l,r=u['text'].split('=')
    ev=lambda s: eval(re.sub(r'(?<=\d)[  ](?=\d)','',s).replace('−','-').replace('☐',str(u['ans'])))
    if ev(l)!=ev(r): bad+=1;print('unk',u)
for c in d['chk']:
    if (c['shown']+c['b']==c['a'])!=c['ok'] or c['sum']!=c['shown']+c['b']: bad+=1;print('chk',c)
for p in d['place']:
    t=p['text'];ans=p['ans']
    ranks=["ед.","дес.","стот.","хил.","десетохил.","стохил.","млн."]
    m=re.match(r'^1 (\S+) \+ (\d) (\S+) = ☐ (\S+)$',t) or re.match(r'^(\d+) (\S+) = 1 (\S+) \+ ☐ (\S+)$',t) or re.match(r'^(\d) (\S+) (\d) (\S+) = (\d) (\S+) ☐ (\S+)$',t)
    if not m: bad+=1;print('place fmt',t);continue
    g=m.groups()
    if t.startswith('1 '):
        ok=ranks.index(g[0])==ranks.index(g[1])+1 and ans==10+int(g[1-0+0]) if False else (ranks.index(g[0])==ranks.index(g[2])+1 and ans==10+int(g[1]))
    elif len(g)==4: ok=ranks.index(g[2])==ranks.index(g[1])+1 and ans==int(g[0])-10
    else: ok=ranks.index(g[1])==ranks.index(g[3])+1 and int(g[4])==int(g[0])-1 and ans==int(g[2])+10
    if not ok: bad+=1;print('place',t,ans)
print('BAD',bad)
