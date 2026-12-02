import sys, json
from playwright.sync_api import sync_playwright

LEVEL = int(sys.argv[1]) if len(sys.argv)>1 else 1
URL = "file:///home/claude/math/math43.html"
NUM = lambda n: str(n)

def run(width, shots, rounds=1):
    errs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": width, "height": 900})
        pg.on("pageerror", lambda e: errs.append(str(e)))
        msgs = []
        pg.goto(URL)
        pg.evaluate("""()=>{const G=window.MG;['genCase','genHalf','genCatch','genCheck','genSolo','genCase2','genHalf2','genCatch2','genCheck2','genSolo2'].forEach(k=>{const f=G[k];G[k]=function(){const r=f.apply(this,arguments);window.__last=r;return r;};});
          window.__msgs=[];window.parent.postMessage=function(m){window.__msgs.push(m)};}""")
        if shots: pg.screenshot(path=f"shot{LEVEL}_{width}_intro.png", full_page=True)
        pg.click(f"button:has-text('Ниво {LEVEL}')")
        for rnd in range(rounds):
            for card in range(5):
                for task in range(10):
                    t = pg.evaluate("window.__last")
                    if card == 0:
                        lab = {"one": "Един корен", "none": "Няма решение", "all": "Всяко число е решение"}[t["answer"]]
                        if task == 0:  # грешен отговор първо
                            wrong = [x for x in ["Един корен", "Няма решение", "Всяко число е решение"] if x != lab][0]
                            pg.click(f"button:has-text('{wrong}')")
                        pg.click(f"button:has-text('{lab}')")
                    elif card == 1:
                        for si, s in enumerate(t["steps"]):
                            inp = pg.locator("input:not([disabled])").last
                            if task == 0 and si == 0:
                                inp.fill("999"); pg.click("text=Провери"); pg.click("text=💡 Подсказка")
                            inp.fill(str(s["blank"]).replace("-", "−")); pg.click("text=Провери")
                    elif card == 2:
                        btns = pg.locator(".lines button")
                        if task == 0 and t["wrong"] != 1: btns.nth(0).click()
                        btns.nth(t["wrong"] - 1).click()
                    elif card == 3:
                        ins = pg.locator("input")
                        if task == 0:
                            ins.nth(0).fill("12345"); ins.nth(1).fill("1"); pg.click("text=Провери сметките")
                        ins.nth(0).fill(str(t["left"])); ins.nth(1).fill(str(t["right"])); pg.click("text=Провери сметките")
                        pg.click("text=Да, корен е" if t["ok"] else "text=Не, не е корен")
                    else:
                        if t["kind"] == "one":
                            if task == 0: pg.fill("input", "777"); pg.click("button:has-text('Провери')")
                            pg.fill("input", str(t["root"])); pg.click("button:has-text('Провери')")
                        elif t["kind"] == "none": pg.click("button:has-text('Няма решение')")
                        else: pg.click("button:has-text('Всяко число')")
                    if shots and task == 0 and rnd == 0:
                        pg.screenshot(path=f"shot{LEVEL}_{width}_card{card+1}.png", full_page=True)
                    pg.click("text=Напред")
                    if pg.locator(".done-banner").count():
                        break
                if shots and rnd == 0 and card == 4: pg.screenshot(path=f"shot{LEVEL}_{width}_end.png", full_page=True)
                if card < 4: pg.click("text=Следваща карта")
            pg.click("text=Нова серия от началото")
        msgs = pg.evaluate("window.__msgs")
        b.close()
    return errs, msgs

if __name__ == "__main__":
    errs, msgs = run(390, True)
    print("errors:", errs)
    done = [m for m in msgs if m.get("type") == "done"]
    print("done msgs:", done, "mistakes:", sum(1 for m in msgs if m.get("type") == "mistake"))
    errs, msgs = run(1100, True, rounds=8)
    print("desktop 8 rounds errors:", errs, "done:", [m for m in msgs if m.get("type") == "done"][-1:])
