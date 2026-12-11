# Минава урока 44 автоматично в headless Chrome (телефон и десктоп), с грешни опити и снимки
from playwright.sync_api import sync_playwright
URL="file:///home/claude/m44/m44.html"
def fr(v):
    from fractions import Fraction
    f=Fraction(v).limit_denominator(100); return str(f.numerator) if f.denominator==1 else f"{f.numerator}/{f.denominator}"
def run(level,width,shots,rounds=1):
    errs=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--no-sandbox"]);pg=b.new_page(viewport={"width":width,"height":900})
        pg.on("pageerror",lambda e:errs.append(str(e)));pg.goto(URL)
        pg.evaluate("""()=>{const G=MG;['genSplit','genHalf','genCatch','genCheck','genSolo'].forEach(k=>{const f=G[k];G[k]=function(){const r=f.apply(this,arguments);window.__last=r;return r;};});}""")
        if shots: pg.screenshot(path=f"/home/claude/m44/s{level}_{width}_intro.png",full_page=True)
        pg.click(f"button:has-text('Ниво {level}')")
        for rnd in range(rounds):
            for card in range(5):
                for task in range(10):
                    t=pg.evaluate("window.__last")
                    if card==0:
                        if task==0: pg.evaluate("a=>{[...document.querySelectorAll('.stack button')].find(b=>b.textContent.replace(/\\s+/g,' ')!==a.replace(/\\s+/g,' ')).click()}",t["ans"])
                        pg.evaluate("a=>{[...document.querySelectorAll('.stack button')].find(b=>b.textContent.replace(/\\s+/g,' ')===a.replace(/\\s+/g,' ')).click()}",t["ans"])
                    elif card in (1,4):
                        ins=pg.locator(".mline input")
                        if task==0: ins.nth(0).fill("99"); pg.click("button:has-text('Провери')")
                        if card==4 and task==0: pg.click("button:has-text('Подсказка')")
                        r=t["roots"]; ins.nth(0).fill(fr(r[1])); ins.nth(1).fill("" if t.get("double") else fr(r[0]))
                        pg.click("button:has-text('Провери')")
                    elif card==2:
                        if task==0: pg.locator(".lines button").nth(3-t["bad"]).click()
                        pg.locator(".lines button").nth(t["bad"]).click()
                    else:
                        ins=pg.locator(".mline input")
                        if task==0: ins.nth(0).fill("77"); pg.click("text=Провери множителите")
                        ins.nth(0).fill(str(t["v1"])); ins.nth(1).fill(str(t["v2"])); pg.click("text=Провери множителите")
                        pg.click("text=Корен е" if t["ok"] else "text=Не е корен")
                    if shots and task==0 and rnd==0: pg.screenshot(path=f"/home/claude/m44/s{level}_{width}_card{card+1}.png",full_page=True)
                    pg.click("text=Напред")
                    if pg.locator(".done-banner").count(): break
                if card<4: pg.click("text=Следваща карта")
            pg.click("text=Нова серия от началото")
        b.close()
    return errs
for lv in (1,2):
    print(lv,"phone",run(lv,390,True));print(lv,"desktop x5",run(lv,1100,False,5))
