# Целият филм в ОДНА заявка → един и същ глас от началото до края (15.12: Ясен избра gemini-3.8-flash-lite-tts).
# Работи с gemini-3.8-flash-lite-tts / gemini-3.8-flash-tts (стилът е в speechMetadata, текстът е дословен).
# ⚠ С gemini-2.5-flash-preview-tts НЕ работи (пропуска абзаци / минути шум).
# Рязане на реплики: вграденото по паузи не е надеждно → ползвай:
#   1) времената на началата от gemini-3.8-flash (JSON {id: s}) → starts.json
#   2) python3 cut_lines.py <папка> <пълен.wav> starts.json → <папка>/audio_new/<id>.wav (прилепва към най-близката тишина)
#   3) python3 verify_lines.py <папка> audio_new → транскрипция; ако първото изречение на реплика е в края на предишната — местиш началото към предишната тишина
# Целият текст на филма в ОДНА заявка (един и същ глас от началото до края), после се реже на реплики по паузите.
# python3 tts_one.py <папка>  → <папка>/audio_one/_full.wav и <id>.wav; старите audio/ не се пипат
import base64, os, sys, time, wave, importlib.util, requests
import numpy as np
D = sys.argv[1]
spec = importlib.util.spec_from_file_location("lines", os.path.join(D, "lines.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
KEY = os.environ["GEMINI_API_KEY"]
MODEL = os.environ.get("TTS_MODEL", "gemini-3.8-flash-lite-tts")
NEW = MODEL.startswith("gemini-3")  # 3.x: текстът е дословен препис, стилът — в speechMetadata; отговорът е WAV (RIFF)
STY = getattr(m, "STYLE38", "warm, calm female teacher explaining to a 12-year-old, clear and unhurried, steady pitch and volume; natural Bulgarian; a pause of about one second between paragraphs")
URL = "https://generativelanguage.googleapis.com/v1beta/models/" + MODEL + ":generateContent?key=" + KEY
STYLE = getattr(m, "STYLE", "Прочети на български с топъл, спокоен глас на учителка, която обяснява на седмокласник, ясно и не бързо. Между абзаците прави ясна пауза от около секунда: ")
OUT = os.path.join(D, "audio_one"); os.makedirs(OUT, exist_ok=True)
CH = int(os.environ.get("CHUNK", "0")) or len(m.LINES); PART = int(os.environ.get("PART", "0"))
LINES = m.LINES[PART * CH:(PART + 1) * CH]
full = os.path.join(OUT, "_%s_c%d_p%d.wav" % (MODEL, CH, PART))
if not os.path.exists(full):
    txt = "\n\n".join(t for _, t, _ in LINES)
    part = {"text": txt, "speechMetadata": {"style": STY}} if NEW else {"text": STYLE + "\n\n" + txt}
    body = {"contents": [{"role": "user", "parts": [part]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Achernar"}}}}}
    r = requests.post(URL, json=body, timeout=600)
    if r.status_code != 200: print(r.status_code, r.text[:400]); sys.exit(1)
    pcm = base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    if pcm[:4] == b"RIFF": open(full, "wb").write(pcm)
    else:
        with wave.open(full, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
w = wave.open(full); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16); SR = 24000
print("цял запис", round(len(x) / SR, 1), "s")
# тишини: рамки по 20 ms
fr = 480; n = len(x) // fr
e = np.array([np.sqrt((x[i*fr:(i+1)*fr].astype(float) ** 2).mean()) for i in range(n)])
quiet = e < max(150, np.percentile(e, 20) * 1.5)
sil = []; i = 0
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        if (j - i) * 0.02 >= 0.35: sil.append(((i + j) / 2 * 0.02, (j - i) * 0.02, i * 0.02, j * 0.02))
        i = j
    else: i += 1
chars = [len(t) for _, t, _ in LINES]; tot = sum(chars); T = len(x) / SR
# граници: за всяка следваща реплика — най-близката дълга тишина до очакваното място (по дял от знаците), след предишната граница
bounds = []; acc = 0; last = 0
for k in range(len(chars) - 1):
    acc += chars[k]; exp = T * acc / tot
    cand = [s for s in sil if s[0] > last + 1.0]
    best = min(cand, key=lambda s: abs(s[0] - exp) / 1.0 - min(s[1], 1.2) * 4)
    bounds.append(best); last = best[0]
cuts = [0.0] + [b[0] for b in bounds] + [T]
for k, (lid, _, _) in enumerate(LINES):
    a, b = int(cuts[k] * SR), int(cuts[k + 1] * SR)
    seg = x[a:b]
    idx = np.where(np.abs(seg) > 300)[0]
    if len(idx): seg = seg[max(0, idx[0] - 2400): idx[-1] + 4800]
    with wave.open(os.path.join(OUT, lid + ".wav"), "wb") as o: o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes(seg.tobytes())
    print(lid, round(cuts[k], 1), "→", round(cuts[k + 1], 1), "пауза", round(bounds[k][1], 2) if k < len(bounds) else "")
