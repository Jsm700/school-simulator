# Качва урок по математика в KV и добавя/обновява реда му в index (не пипа другите уроци)
# CF_TOKEN=… python3 upload_lesson.py група meta.json built.html kvKey id "Заглавие" "Подзаглавие"
# ВНИМАНИЕ: KV връща стария index до ~60 s след запис. При няколко урока подред — изчакай 65 s между качванията или добави редовете с един общ запис.
import json, os, sys, requests
A="4239e8beb5ed1adb6a01f4a619056002"; N="af61fdafd9204f7fa5f357da9bb17256"; T=os.environ["CF_TOKEN"]
B=f"https://api.cloudflare.com/client/v4/accounts/{A}/storage/kv/namespaces/{N}"; H={"Authorization":f"Bearer {T}"}
grp, meta, html, key, lid, title, sub = sys.argv[1:8]
c=json.load(open(meta)); c["interactive"]={"title":"Опит на живо","html":open(html).read(),"version":"1","kind":"math"}
r=requests.put(f"{B}/values/{key}",headers={**H,"Content-Type":"application/json"},data=json.dumps(c,ensure_ascii=False).encode()); print(key,r.status_code,r.json().get("success"))
idx=requests.get(f"{B}/values/index",headers=H).json(); g=idx[grp]
old=[l for l in g["lessons"] if l["kvKey"]==key]
row={"id":lid,"title":title,"subtitle":sub,"topics":[],"topicLabels":{},"kvKey":key,"hasInteractive":True}
if old and old[0].get("video"): row["video"]=old[0]["video"]
g["lessons"]=[l for l in g["lessons"] if l["kvKey"]!=key]+[row]
g["lessons"].sort(key=lambda l:int(l["id"]))
r=requests.put(f"{B}/values/index",headers={**H,"Content-Type":"application/json"},data=json.dumps(idx,ensure_ascii=False).encode()); print("index",r.status_code,r.json().get("success"),[l["id"] for l in g["lessons"]])
