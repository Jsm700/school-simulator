# Проверка на гласа: транскрипция на всяка реплика с Gemini и сравнение с текста.
# python3 check_audio.py <папка на филма>   (env GEMINI_API_KEY)
import base64, os, sys, importlib.util, requests, difflib, re
D = sys.argv[1]
spec = importlib.util.spec_from_file_location("lines", os.path.join(D, "lines.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent?key=" + os.environ["GEMINI_API_KEY"]
ASK = ("Транскрибирай дословно този български запис, точно каквото се чува (числата с думи). После на нов ред, започващ с 'БЕЛЕЖКИ:', "
       "посочи думи с грешно ударение, неясно произнесени думи или чужд акцент. Ако няма — 'БЕЛЕЖКИ: няма'.")
norm = lambda s: re.sub(r"[^а-яa-z ]", "", s.lower().replace("—", " ")).split()
for lid, text, _ in m.LINES:
    b = base64.b64encode(open(os.path.join(D, "audio", lid + ".wav"), "rb").read()).decode()
    try:
        r = requests.post(URL, json={"contents": [{"parts": [{"inlineData": {"mimeType": "audio/wav", "data": b}}, {"text": ASK}]}]}, timeout=180)
        out = r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()
    except Exception as e:
        print(lid, "ГРЕШКА", str(e)[:200]); continue
    tr, _, notes = out.partition("БЕЛЕЖКИ:")
    ratio = difflib.SequenceMatcher(None, norm(text), norm(tr)).ratio()
    print(f"{lid} {ratio:.2f} | {notes.strip()[:300]}")
    if ratio < 0.9: print("   текст:", text, "\n   чуто: ", tr.strip())
