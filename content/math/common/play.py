# Минава урок по общия шаблон в headless Chrome: python3 play.py <сглобен.html> <папка за снимки>
# На първата задача от всяка карта греши ДВА пъти и проверява, че „Подробно решение“ още е там, отваря се и не се дублира. Връща грешките от страницата.
import sys, json
from fractions import Fraction
from playwright.sync_api import sync_playwright
URL = "file://" + sys.argv[1]; OUT = sys.argv[2]
def fr(v):
    f = Fraction(v).limit_denominator(1000); return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"
def steps_ok(pg, errs, where):
    """след два грешни опита: бутонът е точно един, отваря се, а след отваряне не се появява втори"""
    link = pg.locator(".card button.steplink:has-text('Подробно решение')")
    if link.count() != 1: errs.append(f"{where}: след 2 грешни бутонът „Подробно решение“ е {link.count()} пъти"); return
    link.click()
    if pg.locator(".card .steps").count() != 1 or pg.locator(".card .steps .st").count() < 1: errs.append(f"{where}: решението не се отваря")
    if link.count(): errs.append(f"{where}: бутонът се дублира след отваряне")
    CHECKED[0] += 1
CHECKED = [0]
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
                    t = pg.evaluate("window.__last"); k = C["kind"]; st = bool(t.get("steps")); w = f"карта {ci+1} ({k})"
                    if k == "quiz":
                        btns = pg.locator(".card .stack button")
                        wrong = 0
                        for i in range(btns.count()):
                            if pg.locator(".fb.ok").count(): break
                            if not btns.nth(i).is_disabled(): btns.nth(i).click(); wrong += pg.locator(".fb.bad").count()
                            if wrong == 2 and st and task == 0 and not pg.locator(".card .steps").count(): steps_ok(pg, errs, w)
                    elif k == "inputs":
                        ins = pg.locator(".card .mline input")
                        if task == 0:
                            for i in range(ins.count()): ins.nth(i).fill("987")
                            pg.click(".card button:has-text('Провери')"); pg.click(".card button:has-text('Провери')")
                            if st: steps_ok(pg, errs, w)
                        if t.get("none"):
                            pg.click(".card button:has-text('Няма решение')")
                        else:
                            vals = [f["val"] for f in t["fields"]]
                            if t.get("anyOrder"): vals = vals[::-1]
                            for i, v in enumerate(vals): ins.nth(i).fill(fr(v))
                            pg.click(".card button:has-text('Провери')")
                    elif k == "ineq":
                        def put(o, v): pg.locator(".card .mline button.sg").nth("<≤>≥".index(o)).click(); pg.locator(".card .mline input").fill(v); pg.click(".card button:has-text('Провери')")
                        if task == 0:
                            put("<", "987"); put(">", "987")
                            if st: steps_ok(pg, errs, w)
                        if t.get("all"): pg.click(".card button:has-text('Всяко число')")
                        elif t.get("none"): pg.click(".card button:has-text('Няма решение')")
                        else: put(t["sign"], fr(t["val"]))
                    elif k == "lines":
                        bl = pg.locator(".card .lines button")
                        if task == 0:
                            other = [i for i in range(1, len(t["lines"])) if i != t["bad"]]
                            for i in other[:2]: bl.nth(i).click()
                            if st and len(other) > 1: steps_ok(pg, errs, w)
                        bl.nth(t["bad"]).click()
                    elif k == "chips":
                        cb = pg.locator(".card .chips button")
                        if task == 0:
                            for i, c in enumerate(t["chips"]):
                                if not c["ok"]: cb.nth(i).click(); break
                            pg.click(".card button:has-text('Провери')"); pg.click(".card button:has-text('Провери')")
                            if st: steps_ok(pg, errs, w)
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
print("проверки на „Подробно решение“ след 2 грешни:", CHECKED[0])
