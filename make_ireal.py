#!/usr/bin/env python3
"""Build an iReal Pro chart for "I'm Done" from the structure the user supplied.

Structure (as given):
  intro         E-, C  x6
  verse         E-, C, G, B- x3
  chorus        C, Am, D, Em, C, Am, D, Em x2
  instrumental  Em, Bm, B, Em, Bm, Em, Bm, Em
  freestyle     Em, C, G, Bm
  bridge        E, B, C#m, G#m, A, B, E, Em
  outro         C, G, Bm, Em

iReal Pro protocol: https://www.irealpro.com/ireal-pro-custom-chord-chart-protocol
  minor chords use "-" (B- = Bm, E- = Em, C#- = C#m, G#- = G#m, A- = Am)
  *A..  rehearsal marks, Z = final bar, T44 = 4/4
"""
from urllib.parse import quote

TITLE = "I'm Done"
COMPOSER = "Schlesinger Rachel"
STYLE = "Rock"
KEY = "E-"   # E minor

M = []
def add(chord, section=None, text=None, ending=None, rep_start=False, rep_end=False):
    M.append(dict(chord=chord, section=section, text=text, ending=ending,
                  rep_start=rep_start, rep_end=rep_end))

# (section letter, label, chords, repeats) — repeats are written out,
# one chord per bar, in the order the user gave them.
SECTIONS = [
    ("A", "INTRO",        ["E-", "C"], 6),
    ("B", "VERSE",        ["E-", "C", "G", "B-"], 3),
    ("C", "CHORUS",       ["C", "A-", "D", "E-", "C", "A-", "D", "E-"], 2),
    ("D", "INSTRUMENTAL", ["E-", "B-", "B", "E-", "B-", "E-", "B-", "E-"], 1),
    ("E", "FREESTYLE",    ["E-", "C", "G", "B-"], 1),
    ("F", "BRIDGE",       ["E", "B", "C#-", "G#-", "A", "B", "E", "E-"], 1),
    ("G", "OUTRO",        ["C", "G", "B-", "E-"], 1),
]

for letter, name, chords, reps in SECTIONS:
    for r in range(reps):
        for i, chord in enumerate(chords):
            first = (r == 0 and i == 0)
            add(chord, letter if first else None, name if first else None)

parts = []
for m in M:
    s = ""
    if m["section"]:
        s += "*" + m["section"]
    if m["rep_start"]:
        s += "{"
    if m["ending"]:
        s += m["ending"]
    s += m["chord"]
    if m["text"]:
        s += "<" + m["text"] + ">"
    if m["rep_end"]:
        s += "}"
    parts.append(s)

CHART = "T44" + " |".join(parts) + " Z"
URL = "irealbook://" + quote(f"{TITLE}={COMPOSER}={STYLE}={KEY}=n={CHART}", safe="")


def readable():
    key_label = f"{KEY[:-1]} minor" if KEY.endswith("-") else f"{KEY} major"
    out = [f"{TITLE} — Rachel Schlesinger", f"{STYLE} · {key_label} · 4/4", ""]
    row_nums, row_chords = [], []

    def flush():
        if row_nums:
            out.append("  ".join(f"{n:>2}" for n in row_nums))
            out.append("  ".join(f"{c:>4}" for c in row_chords))
            out.append("")
            row_nums.clear()
            row_chords.clear()

    for idx, m in enumerate(M, 1):
        if m["section"]:
            flush()
            out.append(f"{m['section']}. {m['text'] or ''}".strip())
        row_nums.append(idx)
        c = m["chord"]
        if m["rep_start"]:
            c = "{" + c
        if m["ending"]:
            c = m["ending"] + c
        if m["rep_end"]:
            c += "}"
        if m["text"]:
            c += f"<{m['text']}>"
        row_chords.append(c)
        if len(row_nums) == 4:
            flush()
    flush()
    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    with open("Im Done.ireal", "w") as f:
        f.write(URL + "\n")
    with open("Im Done.html", "w") as f:
        f.write(
            "<!doctype html><meta charset=\"utf-8\">"
            f"<title>{TITLE}</title>"
            f"<h1>{TITLE}</h1>"
            "<p>Tap to import into iReal Pro.</p>"
            f"<a href=\"{URL}\">Open “{TITLE}” in iReal Pro</a>\n"
        )
    with open("Im Done - chart.txt", "w") as f:
        f.write(readable())
    print(URL)
