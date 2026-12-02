import json, sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
T=standard_transformations+(implicit_multiplication_application,);x=sp.symbols('x')
def P(s): return parse_expr(s.replace('−','-').replace('·','*').replace('²','**2').replace('{','(').replace('}',')'),transformations=T,local_dict={'x':x})
def E(s): l,r=s.split('='); return sp.expand(P(l)-P(r))
def kind(e):
    a=e.coeff(x,1); b=e.subs(x,0)
    if e.coeff(x,2)!=0: return 'quad'
    return 'one' if a!=0 else ('all' if b==0 else 'none')
d=json.load(open('samples2.json'));bad=0
for c in d['case']:
    e=E(c['text'])
    if kind(e)!=c['answer']: bad+=1;print('CASE',c)
    st=c['why'].split(':',1)[1].split('→')[0]
    if sp.expand(E(st)-e)!=0: bad+=1;print('CASE steps',c)
    red=c['why'].split('→')[1]
    if sp.simplify(E(red)-e)!=0 and sp.simplify(E(red)+e)!=0: bad+=1;print('CASE red',c)
for h in d['half']:
    e=E(h['eq']); 
    if sp.solve(e,x)!=[h['root']]: bad+=1;print('H root',h)
    s=h['steps']; L=s[0]['blank']
    e2=E(s[1]['pre']+str(s[1]['blank']))
    if sp.expand(e2-L*e)!=0: bad+=1;print('H s2',h)
    R=int(s[2]['post'].split('=')[1].replace('−','-'))
    if s[2]['blank']*h['root']!=R or sp.expand(E(f"({s[2]['blank']})*x={R}")-e2)!=0: bad+=1;print('H s3',h)
    if s[3]['blank']!=h['root']: bad+=1
for c in d['catch']:
    e=E(c['eq']);
    if sp.solve(e,x)!=[c['root']]: bad+=1;print('C root',c)
    ok=[sp.solve(E(l),x)==[c['root']] for l in c['lines']]
    first=[i+1 for i,o in enumerate(ok) if not o]
    if not first or first[0]!=c['wrong']: bad+=1;print('C wrong',c,ok)
for c in d['check']:
    e=E(c['eq']); r=sp.solve(e,x)
    if len(r)!=1 or (c['x']==r[0])!=c['ok']: bad+=1;print('K',c)
    l,rr=c['eq'].split('=')
    if P(l).subs(x,c['x'])!=c['left'] or P(rr).subs(x,c['x'])!=c['right']: bad+=1;print('K val',c)
for s in d['solo']:
    e=E(s['eq']); k=kind(e)
    if k!=s['kind'] or (k=='one' and sp.solve(e,x)!=[s['root']]): bad+=1;print('S',s)
    if s.get('lcm'):
        l=s['hints'][1].split('\n')[1]
        if sp.expand(E(l)-s['lcm']*e)!=0: bad+=1;print('S hint',s)
print('BAD',bad)
