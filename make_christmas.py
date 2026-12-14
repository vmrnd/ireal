#!/usr/bin/env python3
"""Build a Christmas carol playlist in iReal Pro's plaintext format.

Playlist format (irealbook://):
  <song1>=<song2>=...=<playlist name>
where each song is:
  title=composer=style=key=n=chart
Songs are separated by a single '=' so the parser reads fields in groups of six.
"""
from urllib.parse import quote

PLAYLIST = "Christmas"

# (title, composer, style, key, meter, [(section, name, [chords])])
SONGS = [
    ("Silent Night", "Gruber Franz Xaver", "Waltz", "C", "34", [
        ("A", "VERSE", [
            "C", "G7", "C", "C", "C", "F", "C", "G7",
            "C", "F", "C", "G7", "C", "F", "C", "G7",
            "C", "F", "C", "G7", "C", "G7", "C", "C",
        ]),
    ]),
    ("Hark! The Herald Angels Sing", "Mendelssohn Felix", "Ballad", "G", "44", [
        ("A", "VERSE", [
            "G", "D7", "G", "C", "G", "D7", "G", "D7",
            "C", "G", "D7", "G", "C", "G", "D7", "G",
        ]),
        ("B", "VERSE", [
            "G", "C", "G", "D7", "G", "C", "G", "D7",
            "G", "C", "G", "D7", "G", "D7", "G", "G",
        ]),
    ]),
    ("O Come All Ye Faithful", "Wade John Francis", "Ballad", "G", "44", [
        ("A", "VERSE", [
            "G", "D7", "G", "D7", "G", "C", "G", "D7",
            "G", "C", "G", "D7", "G", "C", "G", "D7",
        ]),
        ("B", "REFRAIN", [
            "C", "G", "D7", "G", "C", "G", "D7", "G",
            "C", "G", "D7", "G", "C", "G", "D7", "G",
        ]),
    ]),
    ("Joy To The World", "Handel George Frideric", "Medium Swing", "D", "44", [
        ("A", "VERSE", [
            "D", "A7", "D", "G", "D", "A7", "D", "D",
        ]),
        ("B", "REFRAIN", [
            "G", "D", "A7", "D", "G", "D", "A7", "D",
        ]),
    ]),
    ("O Holy Night", "Adam Adolphe", "Ballad", "C", "44", [
        ("A", "VERSE", [
            "C", "F", "C", "G", "C", "F", "C", "G",
            "C", "F", "C", "G", "A-", "G", "F", "C",
        ]),
        ("B", "CHORUS", [
            "G", "C", "G", "C", "G", "C", "G", "C",
            "A-", "E-", "F", "C", "G", "C", "F", "C",
        ]),
    ]),
    ("The First Noel", "Traditional", "Ballad", "D", "44", [
        ("A", "VERSE", [
            "D", "A", "D", "A", "D", "G", "D", "A",
            "D", "A", "D", "A", "D", "G", "D", "A",
        ]),
        ("B", "REFRAIN", [
            "D", "A", "D", "A", "D", "G", "D", "A",
        ]),
    ]),
]


def chart(song):
    _, _, _, _, meter, sections = song
    parts = []
    for letter, name, chords in sections:
        for i, chord in enumerate(chords):
            s = ""
            if i == 0:
                s += "*" + letter
            s += chord
            if i == 0 and name:
                s += "<" + name + ">"
            parts.append(s)
    return "T" + meter + " |".join(parts) + " Z"


def song_string(song):
    title, composer, style, key, meter, _ = song
    return f"{title}={composer}={style}={key}=n={chart(song)}"


def song_url(song):
    return "irealbook://" + quote(song_string(song), safe="")


def playlist_url():
    body = "=".join(song_string(s) for s in SONGS) + "=" + PLAYLIST
    return "irealbook://" + quote(body, safe="")


if __name__ == "__main__":
    pl = playlist_url()
    with open("Christmas.ireal", "w") as f:
        f.write(pl + "\n")
    links = "\n".join(
        f'<li><a href="{song_url(s)}">{s[0]}</a></li>' for s in SONGS
    )
    with open("Christmas.html", "w") as f:
        f.write(
            "<!doctype html><meta charset=\"utf-8\">"
            "<title>Christmas</title>"
            "<h1>Christmas</h1>"
            f"<p><a href=\"{pl}\">Open the whole playlist in iReal Pro</a></p>"
            "<p>Or import one at a time:</p>"
            f"<ul>{links}</ul>\n"
        )
    print(pl)
