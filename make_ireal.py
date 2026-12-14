#!/usr/bin/env python3
"""Build an iReal Pro chart for "I'm Done" from the structure the user supplied.

Form:
  intro         Em, C x4
  verse         Em, C, G, Bm x4
  chorus        C, Am, D, Em x2
  verse         Em, C, G, Bm x4
  chorus        C, Am, D, Em x2
  instrumental  Em, Bm, B, Em, Bm, Em, Bm, Em
  bridge        E, B, C#m, G#m, A, B, E, Em
  chorus        C, Am, D, Em x2
  outro         Em, C, G, Bm

Sections are iReal rehearsal marks *A..*F, one letter per section type
(A intro, B verse, C chorus, D instrumental, E bridge, F outro).
Each section is a multiple of four bars, so it starts at the top of a
system.  Repeated sections use repeat bars plus <Nx>; the intro is written
out so the Verse still lands on a new line.

iReal Pro protocol: https://www.irealpro.com/ireal-pro-custom-chord-chart-protocol
  minor chords use "-" (B- = Bm, E- = Em, C#- = C#m, G#- = G#m, A- = Am)
  *A..  rehearsal marks, Z = final bar, T44 = 4/4
"""
from urllib.parse import quote

TITLE = "I'm Done"
COMPOSER = "Schlesinger Rachel"
STYLE = "Rock"
KEY = "E-"   # E minor

# (section letter, label, chords, repetitions, write_out)
#   write_out=True  -> print the chords that many times (no repeat bars)
#   write_out=False -> print once inside { }, with <Nx>
FORM = [
    ("A", "INTRO",        ["E-", "C"], 4, True),
    ("B", "VERSE",        ["E-", "C", "G", "B-"], 4, False),
    ("C", "CHORUS",       ["C", "A-", "D", "E-"], 2, False),
    ("B", "VERSE",        ["E-", "C", "G", "B-"], 4, False),
    ("C", "CHORUS",       ["C", "A-", "D", "E-"], 2, False),
    ("D", "INSTRUMENTAL", ["E-", "B-", "B", "E-", "B-", "E-", "B-", "E-"], 1, True),
    ("E", "BRIDGE",       ["E", "B", "C#-", "G#-", "A", "B", "E", "E-"], 1, True),
    ("C", "CHORUS",       ["C", "A-", "D", "E-"], 2, False),
    ("F", "OUTRO",        ["E-", "C", "G", "B-"], 1, True),
]

M = []
for letter, name, chords, reps, write_out in FORM:
    seq = chords * reps if write_out else chords
    for i, chord in enumerate(seq):
        first, last = i == 0, i == len(seq) - 1
        use_repeat = (not write_out) and reps > 1
        # Section name under the first chord; repeat count under the last.
        text = None
        if first:
            text = name
        elif last and use_repeat:
            text = f"{reps}x"
        M.append(dict(
            chord=chord,
            section=letter if first else None,
            rep_start=first and use_repeat,
            rep_end=last and use_repeat,
            text=text,
        ))

parts = []
for m in M:
    s = ""
    if m["section"]:
        s += "*" + m["section"]
    if m["rep_start"]:
        s += "{"
    s += m["chord"]
    if m["text"]:
        s += "<" + m["text"] + ">"
    if m["rep_end"]:
        s += "}"
    parts.append(s)

CHART = "T44" + " |".join(parts) + " Z"
URL = "irealbook://" + quote(f"{TITLE}={COMPOSER}={STYLE}={KEY}=n={CHART}", safe="")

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
    print(URL)
