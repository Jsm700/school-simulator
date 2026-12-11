# Минава урок по общия шаблон в headless Chrome: python3 play.py <сглобен.html> <папка за снимки>
# Прави и по един грешен опит на първата задача от всяка карта. Връща грешките от страницата.
import sys, json
from fractions import Fraction
from playwright.sync_api import sync_playwright
URL = "file://" + sys.argv[1]; OUT = sys.argv[2]
def fr(v):
    f = Fraction(v).limit_denominator(1000); return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"
def run(level, width, shots, rounds=1):
    errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--no-sandbox"]); pg = b.new_page(viewport={"width": width, "height": 900})
        pg.on("pageerror", lambda e: errs.append(str(e))); pg.goto(URL)
        cards = pg.evaluate("LESSON.cards.map(c=>({kind:c.kind,gen:c.gen}))")
        pg.evaluate("""()=>{LESSON.cards.forEach(c=>{const f=MG[c.gen];if(f.__w)return;MG[c.gen]=function(){const r=f.apply(this,arguments);window.__last=r;return r;};MG[c.gen].__w=1;});}""")
        if shots: pg.screenshot(path=f"{OUT}/s{level}_{width}_intro.png", full_page=True)
        pg.click(f"button:has-text('Ниво {level}')")
        for rnd in range(rounds):
            for ci, C in enumerate(cards):
                for task in range(12):
                    t = pg.evaluate("window.__last"); k = C["kind"]
                    if k == "quiz":
                        btns = pg.locator(".card .stack button")
                        for i in range(btns.count()):
                            if pg.locator(".fb.ok").count(): break
                            if not btns.nth(i).is_disabled(): btns.nth(i).click()
                    elif k == "inputs":
                        ins = pg.locator(".card .mline input")
                        if task == 0:
                            for i in range(ins.count()): ins.nth(i).fill("987")
                            pg.click(".card button:has-text('Провери')")
                        if t.get("none"):
                            pg.click(".card button:has-text('Няма решение')")
                        else:
                            vals = [f["val"] for f in t["fields"]]
                            if t.get("anyOrder"): vals = vals[::-1]
                            for i, v in enumerate(vals): ins.nth(i).fill(fr(v))
                            pg.click(".card button:has-text('Провери')")
                    elif k == "lines":
                        bl = pg.locator(".card .lines button")
                        if task == 0:
                            other = [i for i in range(1, len(t["lines"])) if i != t["bad"]]
                            if other: bl.nth(other[0]).click()
                        bl.nth(t["bad"]).click()
                    elif k == "chips":
                        cb = pg.locator(".card .chips button")
                        if task == 0:
                            for i, c in enumerate(t["chips"]):
                                if not c["ok"]: cb.nth(i).click(); break
                            pg.click(".card button:has-text('Провери')")
                            for i, c in enumerate(t["chips"]):
                                if not c["ok"] and "sel" in (cb.nth(i).get_attribute("class") or ""): cb.nth(i).click()
                        for i, c in enumerate(t["chips"]):
                            cls = cb.nth(i).get_attribute("class") or ""
                            if c["ok"] and "sel" not in cls: cb.nth(i).click()
                        pg.click(".card button:has-text('Провери')")
                    if not pg.locator(".fb.ok").count(): errs.append(f"card {ci} task {task}: не мина ({k})")
                    if shots and task == 0 and rnd == 0: pg.screenshot(path=f"{OUT}/s{level}_{width}_card{ci+1}.png", full_page=True)
                    pg.click("text=Напред")
                    if pg.locator(".done-banner").count(): break
                if ci < len(cards) - 1: pg.click("text=Следваща карта")
            pg.click("text=Нова серия от началото")
        b.close()
    return errs
for lv in (1, 2):
    print(lv, "phone", run(lv, 390, True)[:5]); print(lv, "desktop x3", run(lv, 1100, False, 3)[:5])
