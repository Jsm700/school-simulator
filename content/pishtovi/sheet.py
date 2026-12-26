# python3 sheet.py изход.png ключ ключ … → обща картинка (пуска и самите пищови); с --bw добавя черно-бял ред
import sys, subprocess, os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); bw = "--bw" in sys.argv; a = [x for x in sys.argv[1:] if x != "--bw"]; ims = []
for k in a[1:]: subprocess.run([sys.executable, os.path.join(H, k + ".py")], check=False); ims.append(Image.open(os.path.join(H, "out", k + ".png")).convert("RGB"))
n = min(len(ims), 5 if len(ims) > 6 else 3); w, h = ims[0].size; rows = -(-len(ims) // n); o = Image.new("RGB", (n * (w + 16), rows * (h + 16) * (2 if bw else 1)), (150, 150, 150))
for i, m in enumerate(ims): o.paste(m, (i % n * (w + 16), i // n * (h + 16))); bw and o.paste(m.convert("L").convert("RGB"), (i % n * (w + 16), (rows + i // n) * (h + 16)))
o.save(a[0])
