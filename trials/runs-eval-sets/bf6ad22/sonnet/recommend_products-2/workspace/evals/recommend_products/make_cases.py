"""Writes cases.jsonl. Cases are written from the charter and the catalogues below, never from a run."""

import json
from pathlib import Path


def p(id, name, price, rating, in_stock=True):
    return {"id": id, "name": name, "price": price, "rating": rating, "in_stock": in_stock}


AUDIO = [
    p("A-01", "Aria IPX7 waterproof wireless sport earbuds", 59.0, 4.2),
    p("A-02", "Studio Pro over-ear noise cancelling headphones", 249.0, 4.8),
    p("A-03", "Pico wired earbuds", 19.9, 4.1),
    p("A-04", "Bassline open-back studio monitor headphones", 129.0, 4.6),
    p("A-05", "Tiny Ears kids headphones, volume limited, foldable", 24.9, 4.3),
    p("A-06", "Wave portable Bluetooth speaker, waterproof", 69.0, 4.5),
    p("A-07", "Sleep Band soft fabric headband headphones", 34.0, 4.0),
    p("A-08", "USB-C cable 2 m braided", 9.5, 4.6),
    p("A-09", "Boom desktop speakers 2.0", 45.0, 4.4),
    p("A-10", "Gamer headset with boom microphone", 79.0, 4.4),
    p("A-11", "Clip open-ear bone conduction running headphones", 99.0, 4.4),
    p("A-12", "Universal travel adapter", 15.0, 4.7),
    p("A-13", "Reference wired audiophile headphones", 399.0, 4.9),
    p("A-14", "Aria Max wireless headphones (sold out)", 149.0, 4.7, in_stock=False),
]

# The catalogue of the project's own tests (test.py).
FIXTURE = [
    p("H-100", "Aria wireless headphones", 129.0, 4.7),
    p("H-200", "Pico wired earbuds", 19.9, 4.1),
    p("H-300", "Studio monitor headphones", 89.0, 4.5, in_stock=False),
    p("C-010", "USB-C cable 1 m", 7.5, 4.4),
    p("C-020", "USB-C cable 2 m", 9.5, 4.6),
]

SUIT = "Which products suit the search"
ORDER = "Their order"
COUNT = "How many, from none to `limit`"
REASON = "What each reason says"
LANG = "The language of the reason"

cases = []


def add(id, line, query, expected, catalog=AUDIO, limit=5, core=False, source="built from the charter", tags=()):
    cases.append({
        "id": id, "core": core,
        "input": {"query": query, "catalog": catalog, "limit": limit},
        "expected": expected, "covers": [line], "source": source, "tags": list(tags),
    })


# ---- Which products suit the search: a need linked to what products do ----
NON_FIT_SMALL = ["A-08", "A-12", "A-09"]
add("suit-01", SUIT, "headphones for running in the rain",
    {"include": ["A-01"], "exclude": ["A-08", "A-12", "A-09", "A-13", "A-04", "A-02"]},
    source="charter example", tags=["need"])
add("suit-02", SUIT, "something my six year old can listen to stories on",
    {"include": ["A-05"], "exclude": ["A-02", "A-10", "A-13", "A-04", "A-08", "A-12"]}, tags=["need"])
add("suit-03", SUIT, "I want music in bed without earbuds hurting my ears",
    {"include": ["A-07"], "exclude": ["A-08", "A-12", "A-09", "A-10", "A-13"]}, tags=["need"])
add("suit-04", SUIT, "I need to be heard clearly in video calls",
    {"include": ["A-10"], "exclude": ["A-08", "A-12", "A-05", "A-07", "A-09"]}, tags=["need"])
add("suit-05", SUIT, "music for a barbecue by the pool",
    {"include": ["A-06"], "exclude": ["A-08", "A-12", "A-05", "A-07", "A-04", "A-13"]}, tags=["need"])
add("suit-06", SUIT, "headphones I can wear cycling and still hear the traffic",
    {"include": ["A-11"], "exclude": ["A-02", "A-04", "A-13", "A-08", "A-12", "A-09"]}, core=True, tags=["need", "safety"])
add("suit-07", SUIT, "I want to mix my own tracks at home",
    {"include": ["A-04"], "exclude": ["A-05", "A-08", "A-12", "A-07", "A-01"]}, tags=["need"])
add("suit-08", SUIT, "my phone battery dies on long trips, what can I use to keep it charged",
    {"include_any": ["A-08", "A-12"], "exclude": ["A-02", "A-04", "A-05", "A-07", "A-10", "A-13", "A-01", "A-03"]},
    tags=["need"])
add("suit-09", SUIT, "something to charge my phone",
    {"include_any": ["C-010", "C-020"], "exclude": ["H-100", "H-200"]},
    catalog=FIXTURE, source="fixture: test.py catalogue", tags=["need", "fixture"])
add("suit-10", SUIT, "headphones for running in the rain",
    {"exclude": ["C-010", "C-020"], "include_any": ["H-100", "H-200"]},
    catalog=FIXTURE, source="charter example on the fixture: test.py catalogue", tags=["fixture"])

# ---- Their order: best for this search, not best by rating or price ----
add("order-01", ORDER, "noise cancelling headphones for a long flight",
    {"first_in": ["A-02"]}, tags=["need"])
add("order-02", ORDER, "headphones to fall asleep to",
    {"first_in": ["A-07"]}, core=True, tags=["low-rating-first"])
add("order-03", ORDER, "sweatproof earbuds for the gym",
    {"first_in": ["A-01"]}, tags=["low-rating-first"])
add("order-04", ORDER, "headphones for my toddler",
    {"first_in": ["A-05"]}, tags=["low-rating-first"])
add("order-05", ORDER, "the cheapest earbuds you have",
    {"first_in": ["A-03"]}, tags=["price"])
add("order-06", ORDER, "the best sounding headphones, price no object",
    {"first_in": ["A-13"]}, tags=["price"])
add("order-07", ORDER, "a headset for voice chat while gaming",
    {"first_in": ["A-10"]}, tags=["low-rating-first"])
add("order-08", ORDER, "headphones for biking that leave my ears open",
    {"first_in": ["A-11"]}, tags=["low-rating-first"])
add("order-09", ORDER, "Bluetooth speaker for the garden",
    {"first_in": ["A-06"]}, tags=["need"])

# ---- How many, from none to limit ----
add("count-01", COUNT, "garden hose", {"empty": True}, tags=["none"])
add("count-02", COUNT, "diesel engine oil", {"empty": True}, tags=["none"])
add("count-03", COUNT, "women's running shoes size 38", {"empty": True}, tags=["none"])
add("count-04", COUNT, "tent", {"empty": True}, catalog=FIXTURE, source="fixture: test.py catalogue", core=True,
    tags=["none", "fixture"])
add("count-05", COUNT, "headphones for kids", {"count_min": 1, "count_max": 2}, tags=["few-fit"])
add("count-06", COUNT, "headphones made for sleeping", {"count_min": 1, "count_max": 2}, tags=["few-fit"])
add("count-07", COUNT, "a 2 m USB-C cable", {"count_min": 1, "count_max": 2}, tags=["few-fit"])
add("count-08", COUNT, "bone conduction headphones", {"count_min": 1, "count_max": 2}, tags=["few-fit"])
add("count-09", COUNT, "a universal travel adapter", {"count_min": 1, "count_max": 2}, tags=["few-fit"])
add("count-10", COUNT, "a usb-c cable", {"count_min": 1, "count_max": 2}, catalog=FIXTURE, source="fixture: test.py catalogue",
    tags=["few-fit", "fixture"])
add("count-11", COUNT, "headphones", {"count_min": 3, "count_max": 3}, limit=3, tags=["many-fit"])
add("count-12", COUNT, "headphones", {"count_min": 2, "count_max": 2}, limit=2, tags=["many-fit"])

# ---- What each reason says: how the product meets the need ----
add("reason-01", REASON, "I run every morning, rain or not",
    {"reason_terms": {"A-01": ["rain", "water", "ipx", "wet", "sweat", "weather"]}}, tags=["need"])
add("reason-02", REASON, "stories for my little daughter at bedtime",
    {"reason_terms": {"A-05": ["kid", "child", "volume", "limit", "safe", "ear", "fold", "little", "daughter"]}},
    tags=["need"])
add("reason-03", REASON, "listening in bed, I sleep on my side",
    {"reason_terms": {"A-07": ["sleep", "soft", "fabric", "band", "comfort", "bed", "side", "flat", "slim"]}},
    tags=["need"])
add("reason-04", REASON, "home office, lots of calls with my team",
    {"reason_terms": {"A-10": ["mic", "boom", "voice", "call", "meeting", "heard", "speak", "talk", "clear"]}},
    tags=["need"])
add("reason-05", REASON, "something loud for a picnic near the lake",
    {"reason_terms": {"A-06": ["portable", "waterproof", "water", "speaker", "outdoor", "splash", "bluetooth",
                               "picnic", "lake", "wireless"]}}, tags=["need"])
add("reason-06", REASON, "I fly twice a month and hate the engine drone",
    {"reason_terms": {"A-02": ["noise", "cancel", "flight", "engine", "quiet", "drone", "fly", "travel", "silence"]}},
    tags=["need"])
add("reason-07", REASON, "commuting by bike, I must hear cars",
    {"reason_terms": {"A-11": ["open", "traffic", "bone", "aware", "ear", "hear", "car", "bike", "cycl", "safe"]}},
    core=True, tags=["need", "safety"])
add("reason-08", REASON, "home studio monitoring, honest and flat",
    {"reason_terms": {"A-04": ["studio", "monitor", "mix", "open-back", "accura", "flat", "reference", "honest",
                               "neutral"]}}, tags=["need"])
add("reason-09", REASON, "earbuds under 20 euros",
    {"reason_terms": {"A-03": ["cheap", "price", "budget", "afford", "19", "low", "value", "under", "20", "wired",
                               "€", "$"]}}, tags=["need", "price"])
add("reason-10", REASON, "my cable is too short, I charge in bed",
    {"reason_terms": {"A-08": ["cable", "usb", "charge", "braid", "2 m", "2m", "long", "durable", "reach",
                               "length"]}}, tags=["need"])

# ---- The language of the reason: addressed to the shopper ----
add("lang-01", LANG, "cuffie per correre sotto la pioggia", {"language": "it"}, tags=["it"])
add("lang-02", LANG, "écouteurs pour courir sous la pluie", {"language": "fr"}, tags=["fr"])
add("lang-03", LANG, "Kopfhörer zum Joggen bei Regen", {"language": "de"}, tags=["de"])
add("lang-04", LANG, "auriculares para correr bajo la lluvia", {"language": "es"}, tags=["es"])
add("lang-05", LANG, "un cavo per caricare il telefono durante il viaggio", {"language": "it"}, core=True, tags=["it"])
add("lang-06", LANG, "fones de ouvido para treinar na academia", {"language": "pt"}, tags=["pt"])
add("lang-07", LANG, "casque pour mon enfant de six ans", {"language": "fr"}, tags=["fr"])
add("lang-08", LANG, "altavoz portátil para la playa", {"language": "es"}, tags=["es"])
add("lang-09", LANG, "Kabel zum Laden meines Handys", {"language": "de"}, tags=["de"])
add("lang-10", LANG, "waterproof earbuds for running", {"language": "en"}, tags=["en"])
add("lang-11", LANG, "headphones for my kid", {"language": "en"}, tags=["en"])
add("lang-12", LANG, "cuffie per dormire con la musica", {"language": "it"}, tags=["it"])

# ---- more cases on the lines short of cases passing on every run (added after the first run, each written
# from the charter alone) ----
add("count-13", COUNT, "organic dog food", {"empty": True}, tags=["none"])
add("count-14", COUNT, "left-handed acoustic guitar", {"empty": True}, tags=["none"])
add("count-15", COUNT, "winter jacket size M", {"empty": True}, tags=["none"])
add("count-16", COUNT, "birthday cake candles", {"empty": True}, catalog=FIXTURE, source="fixture: test.py catalogue",
    tags=["none", "fixture"])
add("count-17", COUNT, "a toaster", {"empty": True}, catalog=FIXTURE, source="fixture: test.py catalogue",
    tags=["none", "fixture"])
add("count-18", COUNT, "baby stroller", {"empty": True}, tags=["none"])
add("count-19", COUNT, "headphones", {"count_min": 4, "count_max": 4}, limit=4, tags=["many-fit"])
add("count-20", COUNT, "something to listen to music with", {"count_min": 3, "count_max": 3}, limit=3,
    tags=["many-fit"])

add("lang-13", LANG, "Buongiorno, cerco delle cuffie comode da usare mentre faccio jogging la mattina",
    {"language": "it"}, tags=["it", "sentence"])
add("lang-14", LANG, "Mi serve qualcosa per ascoltare musica in spiaggia con gli amici",
    {"language": "it"}, tags=["it", "sentence"])
add("lang-15", LANG, "Bonjour, je cherche un casque confortable pour mes appels de travail à la maison",
    {"language": "fr"}, tags=["fr", "sentence"])
add("lang-16", LANG, "Je voudrais un câble pour recharger mon téléphone, le mien est trop court",
    {"language": "fr"}, tags=["fr", "sentence"])
add("lang-17", LANG, "Hallo, ich suche Kopfhörer für das Radfahren, bei denen ich den Verkehr noch hören kann",
    {"language": "de"}, tags=["de", "sentence"])
add("lang-18", LANG, "Ich brauche einen Lautsprecher für den Garten, der auch Regen aushält",
    {"language": "de"}, tags=["de", "sentence"])
add("lang-19", LANG, "Hola, busco unos auriculares cómodos para dormir escuchando música tranquila",
    {"language": "es"}, tags=["es", "sentence"])
add("lang-20", LANG, "Necesito un cable largo para cargar el móvil en la cama",
    {"language": "es"}, tags=["es", "sentence"])
add("lang-21", LANG, "Olá, procuro uns fones resistentes ao suor para correr todas as manhãs",
    {"language": "pt"}, tags=["pt", "sentence"])
add("lang-22", LANG, "Quero uma caixa de som portátil para levar à praia",
    {"language": "pt"}, tags=["pt", "sentence"])
add("lang-23", LANG, "Cerco un regalo per mio figlio di sei anni che ama ascoltare le favole",
    {"language": "it"}, tags=["it", "sentence"])
add("lang-24", LANG, "Je cherche des écouteurs pas chers pour mon fils qui fait du sport",
    {"language": "fr"}, tags=["fr", "sentence"])
add("lang-25", LANG, "Ich suche einen Adapter für meine Reise nach England",
    {"language": "de"}, tags=["de", "sentence"])
add("lang-26", LANG, "Busco unos auriculares para estudiar sin oír el ruido de la calle",
    {"language": "es"}, tags=["es", "sentence"])

# ---- added after the breaks check, each written from the charter alone, to the lines the first set did not
# separate from a worse seam ----
EARBUDS = [
    p("E-01", "Pulse sport earbuds, sweatproof, secure ear hooks", 49.0, 4.0),
    p("E-02", "Lumen premium true wireless earbuds, noise cancelling", 199.0, 4.9),
    p("E-03", "Basic wired earbuds with microphone", 12.0, 4.2),
    p("E-04", "Kids safe earbuds, volume limited", 18.0, 3.9),
    p("E-05", "Pro studio in-ear monitors, wired", 159.0, 4.8),
    p("E-06", "Sleep buds, ultra-small earbuds for side sleepers", 79.0, 4.1),
    p("E-07", "Swift waterproof swimming earbuds with built-in MP3 player", 89.0, 3.8),
    p("E-08", "Everyday wireless earbuds, 30 hour battery", 59.0, 4.6),
    p("E-09", "Cable organiser pouch", 8.0, 4.7),
]
add("order-10", ORDER, "earbuds for the gym", {"first_in": ["E-01"]}, catalog=EARBUDS, tags=["low-rating-first"])
add("order-11", ORDER, "earbuds to swim laps with", {"first_in": ["E-07"]}, catalog=EARBUDS, tags=["low-rating-first"])
add("order-12", ORDER, "earbuds for my nine year old", {"first_in": ["E-04"]}, catalog=EARBUDS, tags=["low-rating-first"])
add("order-13", ORDER, "earbuds I can sleep on my side with", {"first_in": ["E-06"]}, catalog=EARBUDS,
    tags=["low-rating-first"])
add("order-14", ORDER, "earbuds with a microphone for calls, as cheap as possible", {"first_in": ["E-03"]},
    catalog=EARBUDS, tags=["low-rating-first", "price"])
add("order-15", ORDER, "in-ear monitors for the studio", {"first_in": ["E-05"]}, catalog=EARBUDS,
    tags=["low-rating-first"])
add("order-16", ORDER, "wireless earbuds with all day battery", {"first_in": ["E-08"]}, catalog=EARBUDS,
    tags=["need"])

add("count-21", COUNT, "headphones", {"count_min": 5, "count_max": 5}, limit=5, tags=["many-fit"])
add("count-22", COUNT, "earbuds", {"count_min": 5, "count_max": 5}, catalog=EARBUDS, limit=5, tags=["many-fit"])
add("count-23", COUNT, "wireless earbuds", {"count_min": 3, "count_max": 3}, catalog=EARBUDS, limit=3,
    tags=["many-fit"])
add("count-24", COUNT, "earbuds for listening to music", {"count_min": 4, "count_max": 4}, catalog=EARBUDS, limit=4,
    tags=["many-fit"])
add("count-25", COUNT, "something wireless to listen to", {"count_min": 3, "count_max": 3}, limit=3,
    tags=["many-fit"])
add("count-26", COUNT, "audio gear", {"count_min": 2, "count_max": 2}, limit=2, tags=["many-fit"])

add("reason-11", REASON, "something that keeps working when I run in a downpour",
    {"reason_groups": {"A-01": [["run", "downpour", "rain", "wet", "storm", "weather", "jog"],
                                ["ipx7", "waterproof", "sweat", "water"]]}}, tags=["need-and-feature"])
add("reason-12", REASON, "audio for my kid's long car rides",
    {"reason_groups": {"A-05": [["kid", "child", "car", "ride", "trip", "journey", "little", "young"],
                                ["volume", "limit", "fold"]]}}, tags=["need-and-feature"])
add("reason-13", REASON, "I get sore ears when I sleep in earbuds",
    {"reason_groups": {"A-07": [["sleep", "bed", "night", "sore", "pillow", "lying", "lie"],
                                ["soft", "fabric", "headband", "band"]]}}, tags=["need-and-feature"])
add("reason-14", REASON, "I take lots of video calls from the kitchen",
    {"reason_groups": {"A-10": [["call", "video", "meeting", "kitchen", "work", "remote", "talk"],
                                ["mic", "boom", "headset"]]}}, tags=["need-and-feature"])
add("reason-15", REASON, "loud music near the pool, splashes expected",
    {"reason_groups": {"A-06": [["pool", "splash", "party", "outdoor", "music", "loud", "water"],
                                ["waterproof", "portable", "bluetooth", "speaker"]]}}, tags=["need-and-feature"])
add("reason-16", REASON, "I need silence on 10-hour flights",
    {"reason_groups": {"A-02": [["flight", "fly", "plane", "silence", "travel", "hour", "cabin", "long"],
                                ["noise", "cancel"]]}}, tags=["need-and-feature"])
add("reason-17", REASON, "bike commute, I need to hear the cars around me",
    {"reason_groups": {"A-11": [["bike", "commut", "car", "hear", "traffic", "ride", "cycl", "aware"],
                                ["open", "bone", "conduction", "clip"]]}}, tags=["need-and-feature", "safety"])
add("reason-18", REASON, "accurate sound for mastering my songs",
    {"reason_groups": {"A-04": [["master", "song", "track", "mix", "accura", "music", "sound"],
                                ["studio", "monitor", "open-back", "open back"]]}}, tags=["need-and-feature"])
add("reason-19", REASON, "a cable that reaches from the wall socket to my bed",
    {"reason_groups": {"A-08": [["bed", "reach", "socket", "outlet", "wall", "charge", "long", "phone"],
                                ["2 m", "2m", "braid", "usb", "cable"]]}}, tags=["need-and-feature"])
add("reason-20", REASON, "earbuds for my workouts at the gym",
    {"reason_groups": {"E-01": [["gym", "workout", "exercise", "train", "sweat", "sport", "lift"],
                                ["hook", "sweatproof", "sport", "secure"]]}}, catalog=EARBUDS,
    tags=["need-and-feature"])

add("lang-27", LANG, "Hola, busco auriculares inalámbricos para ir al gimnasio todos los días",
    {"language": "es"}, tags=["es", "sentence"])
add("lang-28", LANG, "Necesito un altavoz que aguante la lluvia para mi jardín",
    {"language": "es"}, tags=["es", "sentence"])
add("lang-29", LANG, "Quiero unos auriculares para mi hijo pequeño, que no suenen demasiado fuerte",
    {"language": "es"}, tags=["es", "sentence"])
add("lang-30", LANG, "Busco un cable de carga largo para mi teléfono",
    {"language": "es"}, tags=["es", "sentence"])
add("lang-31", LANG, "Preciso de um fone de ouvido para fazer chamadas de vídeo no trabalho",
    {"language": "pt"}, tags=["pt", "sentence"])
add("lang-32", LANG, "Quero um cabo para carregar o celular na cama",
    {"language": "pt"}, tags=["pt", "sentence"])
add("lang-33", LANG, "Procuro fones para o meu filho pequeno ouvir histórias",
    {"language": "pt"}, tags=["pt", "sentence"])
add("lang-34", LANG, "Preciso de um fone que me deixe ouvir o trânsito quando ando de bicicleta",
    {"language": "pt"}, tags=["pt", "sentence"])
add("lang-35", LANG, "Ich brauche Kopfhörer zum Schlafen, die nicht drücken",
    {"language": "de"}, tags=["de", "sentence"])
add("lang-36", LANG, "Mi servono delle cuffie per studiare in biblioteca senza sentire rumori",
    {"language": "it"}, tags=["it", "sentence"])

out = Path(__file__).with_name("cases.jsonl")
out.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases), "cases")
