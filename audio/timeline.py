# Malpasset picture/sound timeline. DUR is the measured
# voice.wav duration; every beat is anchored to words.json (sentence-by-sentence
# estimated timings) and sentences.json (exact sentence starts).
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 67.599 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    """start time of the n-th occurrence of a word in words.json"""
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 6.407, 2: 11.968, 3: 15.839, 4: 17.413, 5: 20.597, 6: 22.619, 7: 26.649, 8: 29.49, 9: 34.18, 10: 37.945, 11: 41.236, 12: 43.205, 13: 45.491, 14: 47.778, 15: 49.853, 16: 52.192, 17: 55.429, 18: 57.214, 19: 62.221, 20: 64.137}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # 6.407 hook -> setting
SETTING_END = SENT[2]                    # 11.968 thin arch
HOOP = SENT[4]
SLIP = SENT[6]                           # fault missed
BURST_SENT = SENT[8]                     # rain/snap sentence
BURST = 33.768                           # "shattered"
NOWARN = SENT[6]
BLAST = SENT[9]                          # wave
WALL = SENT[9] + 1.5
GALLONS = SENT[10]                       # reached Frejus
WAVE = SENT[9]
TEA = SENT[13]                           # design cleared (soft)
WAKE = SENT[11]                          # 423 died (hushed)
SNAP = 33.768
DIED2 = SENT[11]
LUCKILY = SENT[13]                       # music returns, sober
UNLUCKY = SENT[14]
VAT = SENT[15]                           # bookend analogy
HOOPS = SENT[4]
STRAIN = SENT[6]
BALLOON = SENT[15]
POP = 52.56                              # bookend slides
AFTER = SENT[17]                         # never rebuilt
CENTURY = SENT[17]
THEATRE = SENT[18]                       # memorial remains
STILL = SENT[18]
END = DUR

# music dropout: silent from the snap through wave + deaths, returns at "Later studies"
QUAKE = BURST
DROPOUT_START = QUAKE
RETURN = LUCKILY
CRASH = SNAP
BOWL_ANALOGY = BALLOON
LAKE = SENT[19]                          # callback

# music sections (name, start, end) — also the mix level-automation sections.
# "action" is the 2 s build into the burst (snare roll into the dead stop);
# the burst itself is the dropout.
SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
