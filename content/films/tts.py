# Гласът на Елена: Gemini TTS (gemini-2.5-flash-preview-tts, глас Achernar) → WAV 24 kHz mono
# python3 tts.py <папка на филма>   (ключ от env GEMINI_API_KEY; вече генерираните WAV не се правят наново)
import base64, json, os, sys, time, wave, importlib.util, requests
D = sys.argv[1]
spec = importlib.util.spec_from_file_location("lines", os.path.join(D, "lines.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
KEY = os.environ["GEMINI_API_KEY"]
MODEL = os.environ.get("TTS_MODEL", "gemini-2.5-flash-preview-tts")  # pro: gemini-2.5-pro-preview-tts (отделен дневен лимит)
URL = "https://generativelanguage.googleapis.com/v1beta/models/" + MODEL + ":generateContent?key=" + KEY
STYLE = getattr(m, "STYLE", "Прочети на български с топъл, спокоен глас на учителка, която обяснява на седмокласник, ясно и не бързо: ")  # lines.py може да даде свой (напр. английски)
os.makedirs(os.path.join(D, "audio"), exist_ok=True)
for lid, text, _ in m.LINES:
    out = os.path.join(D, "audio", lid + ".wav")
    if os.path.exists(out): continue
    body = {"contents": [{"parts": [{"text": STYLE + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Achernar"}}}}}
    for attempt in range(3):
        try:
            r = requests.post(URL, json=body, timeout=180)
        except requests.RequestException as e:
            print(lid, 'мрежа:', type(e).__name__); time.sleep(5); continue
        if r.status_code == 200:
            try:
                pcm = base64.b64decode(r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]); break
            except Exception as e:
                print(lid, "празен отговор", str(r.text)[:200])
        else:
            print(lid, r.status_code, r.text[:400])
            if r.status_code == 429: sys.exit(1)
        time.sleep(5)
    else:
        continue
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    print(lid, round(len(pcm) / 48000, 2), "s")
