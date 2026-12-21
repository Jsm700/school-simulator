# Учко — инструкции за втори Claude акаунт (филмчета)

Прочети целия файл, преди да започнеш. Пиши на български, кратко, с мъжки род към Ясен.
Давай по ЕДНА стъпка/въпрос наведнъж и чакай отговор.

## Какво е проектът
Учко (uchko.bg) — образователно приложение/сайт за български ученици. Repo: `Jsm700/school-simulator`.
Филмчетата са анимирани уроци с глас: кадрите се рисуват в Python (cairo) и се лепят върху готов звук.

## Твоята роля — САМО картината на филмчета
- Правиш: план на сцените → рисуване (`film.py` + собствен модул с рисунки) → кадри за самопроверка → видео → поправки → качване на видеото в R2 с НОВО име + commit на кода.
- НЕ пипаш: KV `index` (каталогът на сайта — пише го само другият акаунт; два записа едновременно се затриват един друг), звука, старите видеа в R2, нищо извън `content/films/`.
- Когато видеото е качено, кажи на Ясен точния R2 ключ (`videos/<kvKey>-vN.mp4`) — закачането в index се прави от другия акаунт.

## Стандарт (решения на Ясен)
- Еталон: Съединението v5 (`content/films/7-istoria-saedinenie/`) — разгледай `plovdiv.py` и `europe.py`, преди да рисуваш.
- Всеки филм — целият по този стандарт, поне една рисунка, направена специално за урока. Без шаблонни рамки/списъци/таблици като основно съдържание.
- Когато се изброяват неща (войска, чети, княз…) — всяко получава иконка/рисунка; картината се сменя с всяко изброено нещо. Човечета „кутийка + кръгче“ не стигат.
- Целта е ефект — детето да се впечатли. Преценката къде е пресолено е твоя.
- Синхрон с думите: `W(T, id, "дума")` — каквото се вижда, съвпада с казаното.
- **Звукът НЕ се пипа.** Ако нещо в звука е грешно — само кажи на Ясен.
- Общи човечета: `content/films/7-bel-uslovno/art.py` (`person()`, `dream()`, `say()`); внасяй с `sys.path.append` (не `insert`).

## Ред на работа
1. План на сцените по реплики с м:сс → чакаш „да“ от Ясен.
2. Рисуване. Много кадри за самопроверка (решетки по 6–9 кадъра), не по един.
3. Пълен рендер → пращаш `film.mp4` на Ясен → поправки.
4. Само след изрично „качвай“: PUT в R2 + commit/push.

## Техника
1. Repo (sparse, за да е бързо):
   `git clone --depth 1 --filter=blob:none --sparse https://github.com/Jsm700/school-simulator repo`
   `git sparse-checkout set --no-cone 'content/films/*.py' 'content/films/<папка>/*' 'content/films/7-bel-uslovno/*' 'content/films/7-istoria-saedinenie/*'`
   Push: Ясен дава в чата fine-grained GitHub токен (само това репо, Contents RW). `git remote set-url origin https://x-access-token:<ТОКЕН>@github.com/Jsm700/school-simulator` → `git fetch --depth=50 origin main && git rebase origin/main && git -c push.negotiate=true push origin HEAD:main`. Токенът НЕ се пише във файлове в репото.
2. Шрифт: `npm pack @expo-google-fonts/nunito` → `800ExtraBold/Nunito_800ExtraBold.ttf`, преименувай семейството на „NunitoU“ с fontTools → `~/.fonts/NunitoU-ExtraBold.ttf`, `fc-cache -f`.
   `pip install --break-system-packages cairocffi fonttools brotli requests shapely opencv-python-headless`
3. Звук: от R2, bucket `uchko-media`, последната папка `films-audio/<папка>/audio_vN/` (или `audio/`, ако няма версии) → `<папка>/audio/`.
   Cloudflare API: `GET https://api.cloudflare.com/client/v4/accounts/<acc>/r2/buckets/uchko-media/objects/<key>`. Account ID и токен — дава ги Ясен в чата, НЕ се пишат в repo.
   Провери: `python3 film.py tl` дава същата дължина като живото видео (`https://media.uchko.bg/videos/<текущо>.mp4`, ffprobe).
4. Кадри: `python3 film.py 12 40 …` → `/tmp/frames`. Рендер: `python3 film.py` → `film.mp4`.
   Сравни звука с живото видео (ffmpeg → raw → corrcoef = 1.0).
5. Качване: `PUT .../objects/videos/<kvKey>-vN.mp4` (Content-Type video/mp4), после провери, че `https://media.uchko.bg/videos/<kvKey>-vN.mp4` се отваря.

## Опашка
| Филм | папка | kvKey | сега |
|---|---|---|---|
| Гъби | `7-biologia-gabi` | `7-biologia-gabi-obshta` | `-v2` → правиш `-v3` |
| Светлина | виж `content/films/` | — | — |
Следващият филм го казва Ясен.
