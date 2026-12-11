# Минава урока автоматично в headless Chrome (телефон и десктоп), с грешни опити и снимки
from playwright.sync_api import sync_playwright
URL="file:///home/claude/m11/m11.html"
def run(level,width,shots,rounds=1):
    errs=[]
    with sync_playwright() as p:
        b=p.chromium.launch(args=["--no-sandbox"]);pg=b.new_page(viewport={"width":width,"height":900})
        pg.on("pageerror",lambda e:errs.append(str(e)));pg.goto(URL)
        pg.evaluate("""()=>{const G=MG11;['genExpand','genWords','genCompare','genOrder','genNeighbor'].forEach(k=>{const f=G[k];G[k]=function(){const r=f.apply(this,arguments);window.__last=r;return r;};});}""")
        if shots: pg.screenshot(path=f"/home/claude/m11/s{level}_{width}_intro.png",full_page=True)
        pg.click(f"button:has-text('Ниво {level}')")
        clickTxt="(a)=>{[...document.querySelectorAll('.opts button,.cmp button')].find(b=>b.textContent===a).click()}"
        for rnd in range(rounds):
            for card in range(5):
                for task in range(10):
                    t=pg.evaluate("window.__last")
                    if card in (0,4) or (card==1 and t.get("mode")=="type"):
                        if task==0: pg.fill(".mline input","12"); pg.click("button:has-text('Провери')")
                        pg.fill(".mline input",str(t["ans"])); pg.click("button:has-text('Провери')")
                    elif card==1:
                        if task==0: pg.evaluate(clickTxt,[o for o in t["opts"] if o!=t["ans"]][0])
                        pg.evaluate(clickTxt,t["ans"])
                    elif card==2:
                        if task==0: pg.evaluate(clickTxt,[s for s in "><=" if s!=t["ans"]][0])
                        pg.evaluate(clickTxt,t["ans"])
                    else:
                        if task==0: pg.evaluate("a=>{[...document.querySelectorAll('.chips button')].find(b=>b.textContent.replace(/\\s/g,'')===a).click()}",str(t["sorted"][-1]))
                        for n in t["sorted"]: pg.evaluate("a=>{[...document.querySelectorAll('.chips button')].find(b=>b.textContent.replace(/\\s/g,'')===a).click()}",str(n))
                    if shots and task==0 and rnd==0: pg.screenshot(path=f"/home/claude/m11/s{level}_{width}_card{card+1}.png",full_page=True)
                    pg.click("text=Напред")
                    if pg.locator(".done-banner").count(): break
                if card<4: pg.click("text=Следваща карта")
            pg.click("text=Нова серия от началото")
        b.close()
    return errs
for lv in (1,2):
    print(lv,"phone",run(lv,390,True));print(lv,"desktop x5",run(lv,1100,False,5))
