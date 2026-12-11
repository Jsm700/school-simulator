# Сглобява урок по общия шаблон: python3 build.py <папка на урока> <изход.html>
# В папката: gen.js (window.MG и window.LESSON)
import sys, os
here = os.path.dirname(os.path.abspath(__file__)); d = sys.argv[1]
p = open(os.path.join(here, "page7.html")).read().replace("/*STYLE*/", open(os.path.join(here, "style.css")).read())
p = p.replace("/*GEN*/", open(os.path.join(here, "mlib.js")).read() + "\n" + open(os.path.join(d, "gen.js")).read())
open(sys.argv[2], "w").write(p)
