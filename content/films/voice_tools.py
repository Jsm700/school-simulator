# Помощни функции за глас: варианти на едно изречение, проверка по слух, слепване. Ключът е в env GEMINI_API_KEY (НЕ в repo-то).
# Пример: from voice_tools import *; tts("Край пътя пасъ́т стада́.", "/tmp/a.wav", 7); print(ph("/tmp/a.wav", ["пасат"])); splice("audio/c2.wav", "/tmp/a.wav", 0, 1.6)
import base64, os, wave, requests, numpy as np
S = 24000
U = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key="
STY = "warm, calm female teacher explaining to a 12-year-old, clear and unhurried, steady pitch and volume; natural Bulgarian; a pause of about one second between paragraphs"

def tts(text, out, seed=7, temp=.6):
    """един запис = 1 от 100-те заявки на ден; False при отказ (429: на минута → изчакай 60 s; на ден → 10:00 бълг. време)"""
    b = {"contents": [{"role": "user", "parts": [{"text": text, "speechMetadata": {"style": STY}}]}],
         "generationConfig": {"responseModalities": ["AUDIO"], "temperature": temp, "seed": seed, "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Achernar"}}}}}
    r = requests.post(U % "gemini-3.8-flash-lite-tts" + os.environ["GEMINI_API_KEY"], json=b, timeout=200)
    if r.status_code != 200: print(r.status_code, r.json()["error"]["message"][-260:]); return False
    open(out, "wb").write(base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])); return True

def ask(f, q):
    b = {"contents": [{"parts": [{"inline_data": {"mime_type": "audio/wav", "data": base64.b64encode(open(f, "rb").read()).decode()}}, {"text": q}]}]}
    return requests.post(U % "gemini-3.8-flash" + os.environ["GEMINI_API_KEY"], json=b, timeout=200).json()["candidates"][0]["content"]["parts"][0]["text"].strip()

def ph(f, words):
    """как звучат думите (звуци + ударение); питай 2 пъти, това е подсказка, решава ухото на Ясен"""
    return ask(f, "Запиши само със звуците, които реално чуваш (не по правопис), думите: " + ", ".join(words) + ". Различавай а/ъ, е/и, с/з. Ударената гласна с главна буква. Само думите, със запетаи.")

def load(f):
    w = wave.open(f); return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float)
def save(f, y):
    w = wave.open(f, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(S); w.writeframes(np.clip(y, -32000, 32000).astype(np.int16).tobytes()); w.close()
def level(y):
    e = np.array([np.sqrt((y[i:i + 480] ** 2).mean()) for i in range(0, len(y) - 480, 480)]); return np.median(e[e > 1200])
def trim(y):
    i = np.where(abs(y) > 500)[0]; return y[max(0, i[0] - 1900):i[-1] + 2400]
def pauses(y, mn=.12, th=250):
    """[(начало, край)] на тишините в секунди"""
    q = [np.sqrt((y[i:i + 480] ** 2).mean()) < th for i in range(0, len(y) - 480, 480)] + [False]; o = []; a = None
    for i, z in enumerate(q):
        if z and a is None: a = i
        if not z and a is not None:
            if (i - a) * .02 >= mn: o.append((round(a * .02, 2), round(i * .02, 2)))
            a = None
    return o
def splice(old, new, a, b=None):
    """заменя old[a:b] (секунди, в средата на пауза) с новия запис, с изравнена сила; b=None → до края"""
    o, n = load(old), trim(load(new)); n = n * level(o) / level(n)
    save(old, np.concatenate([o[:int(a * S)], n, o[int(b * S):] if b else np.zeros(int(.1 * S))]))
