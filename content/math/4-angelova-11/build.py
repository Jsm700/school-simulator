# Сглобява страницата: /*STYLE*/ и /*GEN*/ → style.css и gen11.js
import sys
d=sys.argv[1] if len(sys.argv)>1 else '.'
p=open(d+'/page11.html').read().replace('/*STYLE*/',open(d+'/style.css').read()).replace('/*GEN*/',open(d+'/gen11.js').read())
open(sys.argv[2] if len(sys.argv)>2 else '/home/claude/m11/m11.html','w').write(p)
