# Сглобява страницата: /*STYLE*/ и /*GEN*/ → style.css и gen44.js
import sys
p=open('page44.html').read().replace('/*STYLE*/',open('style.css').read()).replace('/*GEN*/',open('gen44.js').read())
open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/m44/m44.html','w').write(p)
