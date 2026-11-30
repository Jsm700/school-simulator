import json, sympy as sp
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
T = standard_transformations + (implicit_multiplication_application,)
x = sp.symbols('x')
def P(s): return parse_expr(s.replace('−','-').replace('·','*'), transformations=T, local_dict={'x':x})
def eqsol(s):
    l,r = s.split('=');  e = sp.expand(P(l)-P(r)); return e
d = json.load(open('samples.json')); bad=0
for c in d['case']:
    e=eqsol(c['text']); a=e.coeff(x,1); b=e.subs(x,0)
    k='one' if a!=0 else ('all' if b==0 else 'none')
    if k!=c['answer']: bad+=1; print('CASE',c)
for c in d['case']:
    if c['answer']=='none':
        e=eqsol(c['text']); const=-e.subs(x,0)  # 0x + (left-right) = 0  ->  0x = -(left-right)
        if ('0·x = '+str(const).replace('-','\u2212')) not in c['why']: bad+=1; print('CASE why',c,const)
for h in d['half']:
    e=eqsol(h['eq']); sol=sp.solve(e,x)
    if sol!=[h['root']]: bad+=1; print('HALF root',h)
    s=h['steps']
    l1 = h['steps'][0]['pre'].strip()+' + ('+str(s[0]['blank'])+')'+s[0]['post']
    if sp.solve(eqsol(l1),x)!=[h['root']]: bad+=1; print('HALF s1',h,l1)
    if s[1]['blank']*h['root']!=int(s[1]['post'].split('=')[1].replace('−','-')): bad+=1; print('HALF s2',h)
for c in d['catch']:
    e=eqsol(c['eq']); root=sp.solve(e,x)
    if root!=[c['root']]: bad+=1; print('CATCH root',c)
    L=c['lines']; ok=[]
    for i,l in enumerate(L):
        ok.append(sp.solve(eqsol(l),x)==[c['root']])
    # first wrong line must be the declared one
    first=[i+1 for i,o in enumerate(ok) if not o]
    if not first or first[0]!=c['wrong']: bad+=1; print('CATCH wrong',c,ok)
for c in d['check']:
    e=eqsol(c['eq']); r=sp.solve(e,x)[0]
    if (c['x']==r)!=c['ok']: bad+=1; print('CHECK',c)
    l,rr=c['eq'].split('=')
    if P(l).subs(x,c['x'])!=c['left'] or P(rr).subs(x,c['x'])!=c['right']: bad+=1; print('CHECK val',c)
for s in d['solo']:
    e=eqsol(s['eq']); a=e.coeff(x,1); b=e.subs(x,0)
    k='one' if a!=0 else ('all' if b==0 else 'none')
    if k!=s['kind'] or (k=='one' and sp.solve(e,x)!=[s['root']]): bad+=1; print('SOLO',s)
print('BAD',bad)
