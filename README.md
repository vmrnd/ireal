# "I'm Done" — iReal Pro chart

Generates an [iReal Pro](https://www.irealpro.com/) chord chart for Rachel Schlesinger's
"I'm Done" from the song structure encoded in `make_ireal.py`.

## Files

| File | What it is |
| --- | --- |
| `make_ireal.py` | Source — encodes the sections/chords and emits the files below |
| `Im Done.ireal` | iReal Pro chart (an `irealbook://` import URL) |
| `Im Done.html` | Click-to-import page for the chart |
| `Im Done - chart.txt` | Human-readable chart, one bar per chord |
| `I'm Done - for performing-Bass_Guitar_(tablature).pdf` | Source bass tablature / reference |
| `render/` | Rendered preview images of the chart |

## Build

```sh
python3 make_ireal.py
```

Rewrites `Im Done.ireal`, `Im Done.html` and `Im Done - chart.txt` from the `SECTIONS`
table in the script. Edit that table (and `TITLE` / `COMPOSER` / `STYLE` / `KEY`) to change
the chart.
