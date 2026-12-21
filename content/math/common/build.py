# Сглобява урок по общия шаблон: python3 build.py <папка на урока> <изход.html>
# В папката: gen.js (window.MG и window.LESSON); по избор trainer.html — вгражда се на мястото на /*TRAINER*/null в gen.js
import sys, os
here = os.path.dirname(os.path.abspath(__file__)); d = sys.argv[1]
p = open(os.path.join(here, "page7.html")).read().replace("/*STYLE*/", open(os.path.join(here, "style.css")).read())
p = p.replace("/*GEN*/", open(os.path.join(here, "mlib.js")).read() + "\n" + open(os.path.join(here, "alib.js")).read() + "\n" + open(os.path.join(here, "glib.js")).read() + "\n" + open(os.path.join(d, "gen.js")).read())
t = os.path.join(d, "trainer.html")
if os.path.exists(t):
    import json
    p = p.replace("/*TRAINER*/null", json.dumps(open(t).read(), ensure_ascii=False).replace("</", "<\\/"))
open(sys.argv[2], "w").write(p)
