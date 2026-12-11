# Минава урока автоматично в headless Chrome (телефон и десктоп), с грешни опити и снимки
import sys
from playwright.sync_api import sync_playwright
URL="file:///home/claude/m19/m19.html"
def run(level,width,shots,rounds=1):
    errs=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--no-sandbox"]);pg=b.new_page(viewport={"width":width,"height":900})
        pg.on("pageerror",lambda e:errs.append(str(e)));pg.goto(URL)
        pg.evaluate("""()=>{const G=MG19;['genConcept','genCompass','genPoints','genSegment','genPyramid'].forEach(k=>{const f=G[k];G[k]=function(){const r=f.apply(this,arguments);window.__last=r;return r;};});}""")
        if shots: pg.screenshot(path=f"/home/claude/m19/s{level}_{width}_intro.png",full_page=True)
        pg.click(f"button:has-text('Ниво {level}')")
        for rnd in range(rounds):
            for card in range(5):
                for task in range(10):
                    t=pg.evaluate("window.__last")
                    if card==0:
                        if task==0:
                            wrong=[o for o in t["opts"] if o!=t["ans"]][0]
                            pg.locator(".opts button",has_text=wrong).first.click()
                        pg.locator(".opts button").filter(has_text=t["ans"]).first.click() if False else pg.evaluate("a=>{[...document.querySelectorAll('.opts button')].find(b=>b.textContent===a).click()}",t["ans"])
                    elif card==1:
                        if task==0: pg.click("text=Завърти пергела")
                        if shots and task==0 and rnd==0: pg.screenshot(path=f"/home/claude/m19/s{level}_{width}_card2a.png",full_page=True)
                        pg.evaluate("v=>{const r=document.querySelector('input[type=range]');r.value=v;r.dispatchEvent(new Event('input'));}",t["mm"])
                        pg.click("text=Завърти пергела")
                    elif card==2:
                        offs=[x["name"] for x in t["pts"] if not x["on"]]
                        if task==0:
                            pg.click(f".pt[data-n='{offs[0]}']"); pg.click("text=Провери точките"); pg.click(f".pt[data-n='{offs[0]}']")
                        for x in t["pts"]:
                            if x["on"]: pg.click(f".pt[data-n='{x['name']}']")
                        pg.click("text=Провери точките")
                        pg.fill(".mline input",str(t["ans"])); pg.click("button:has-text('Провери')")
                    elif card==3:
                        if task==0: pg.fill(".mline input","1"); pg.click("button:has-text('Провери')"); pg.click("button:has-text('Подсказка')"); pg.click("button:has-text('Още подсказка')")
                        pg.fill(".mline input",str(t["ans"])); pg.click("button:has-text('Провери')")
                    else:
                        ins=pg.locator(".brick input")
                        if task==0: ins.nth(0).fill("1"); pg.click("button:has-text('Провери')")
                        for j in range(ins.count()):
                            x=ins.nth(j)
                            if x.is_enabled(): x.fill(x.get_attribute("data-v"))
                        pg.click("button:has-text('Провери')")
                    if shots and task==0 and rnd==0: pg.wait_for_timeout(1700); pg.screenshot(path=f"/home/claude/m19/s{level}_{width}_card{card+1}.png",full_page=True)
                    pg.click("text=Напред")
                    if pg.locator(".done-banner").count(): break
                if card<4: pg.click("text=Следваща карта")
            pg.click("text=Нова серия от началото")
        b.close()
    return errs
for lv in (1,2):
    print(lv,"phone",run(lv,390,True));print(lv,"desktop x5",run(lv,1100,False,5))
