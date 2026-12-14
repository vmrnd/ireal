# iReal Pro charts — "I'm Done" and a Christmas playlist

Generates [iReal Pro](https://www.irealpro.com/) import links from small Python scripts.

## Files

| File | What it is |
| --- | --- |
| `make_ireal.py` | "I'm Done" — structure/chord chart generator |
| `Im Done.ireal` | "I'm Done" chart (`irealbook://` import URL) |
| `Im Done.html` | Click-to-import page for "I'm Done" |
| `make_christmas.py` | Six carols — playlist generator |
| `Christmas.ireal` | Christmas playlist (`irealbook://` import URL) |
| `Christmas.html` | Click-to-import page (playlist + individual songs) |

## Build

```sh
python3 make_ireal.py
python3 make_christmas.py
```

`make_ireal.py` builds "I'm Done" from the `FORM` table (sections, repeat counts, key).
`make_christmas.py` builds the playlist from the `SONGS` table.

To change a chart, edit the relevant table (and `TITLE` / `COMPOSER` / `STYLE` / `KEY`).
