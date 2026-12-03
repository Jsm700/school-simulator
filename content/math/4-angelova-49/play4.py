import sys
from playwright.sync_api import sync_playwright
LEVEL=int(sys.argv[1]);URL="file:///home/claude/math4/math4.html"
def run(width,shots,rounds=1):
    errs=[]
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=b.new_page(viewport={"width":width,"height":900})
        pg.on("pageerror",lambda e:errs.append(str(e)));pg.goto(URL)
        pg.evaluate("""()=>{const G=MG4;['genPlace','genColumn','genHidden','genUnknown','genCheck'].forEach(k=>{const f=G[k];G[k]=function(){const r=f.apply(this,arguments);window.__last=r;return r;};});}""")
        if shots: pg.screenshot(path=f"s{LEVEL}_{width}_intro.png",full_page=True)
        pg.click(f"button:has-text('Ниво {LEVEL}')")
        for rnd in range(rounds):
            for card in range(5):
                for task in range(10):
                    t=pg.evaluate("window.__last")
                    if card==0:
                        if task==0: pg.fill("input","999"); pg.click("text=Провери")
                        pg.fill("input:not([disabled])",str(t["ans"])); pg.click("text=Провери")
                    elif card==1:
                        L=len(t["cols"]); rl=len(str(t["r"]))
                        for i in range(rl):
                            k=L-1-i; c=t["cols"][i]
                            cell=pg.locator("tr.res td").nth(k+1).locator("input")
                            if task==0 and i==0:
                                cell.fill(str((c["res"]+1)%10)); pg.click("text=Провери цифрата"); pg.click("text=💡 Подсказка")
                            cell.fill(str(c["res"])); pg.click("text=Провери цифрата")
                            if task==0 and i==1 and shots: pg.screenshot(path=f"s{LEVEL}_{width}_colmid.png",full_page=True)
                    elif card==2:
                        ins=pg.locator(".cell input")
                        if task==0: ins.nth(0).fill("x"); pg.click("button:has-text('Провери')")
                        n=ins.count()
                        for j in range(n):
                            x=ins.nth(j)
                            if x.is_enabled(): x.fill(x.get_attribute("data-v"))
                        pg.click("button:has-text('Провери')")
                    elif card==3:
                        if task==0: pg.fill("input","1"); pg.click("button:has-text('Провери')"); pg.click("button:has-text('Подсказка')"); pg.click("button:has-text('Още подсказка')")
                        pg.fill("input",str(t["ans"])); pg.click("button:has-text('Провери')")
                    else:
                        if task==0: pg.fill("input","1"); pg.click("text=Провери сбора")
                        pg.fill("input",str(t["sum"])); pg.click("text=Провери сбора")
                        pg.click("text=Вярно е" if t["ok"] else "text=Има грешка")
                    if shots and task==0 and rnd==0: pg.screenshot(path=f"s{LEVEL}_{width}_card{card+1}.png",full_page=True)
                    pg.click("text=Напред")
                    if pg.locator(".done-banner").count(): break
                if card<4: pg.click("text=Следваща карта")
            pg.click("text=Нова серия от началото")
        b.close()
    return errs
print("phone",run(390,True));print("desktop x5",run(1100,True,5))
