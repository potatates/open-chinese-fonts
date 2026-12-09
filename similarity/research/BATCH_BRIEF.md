# Brief for writing a font batch (Dec 2026 round)

Goal: turn a list of already-license-checked fonts into a batch script that adds them to 字相.
Do NOT run `commit()` and do NOT edit src/data/fonts.json or similarity/sources.json — only write your batch file.

## Batch file format
Write `similarity/research/batches/batch_<letter>.py` (project folder, durable):

```python
import sys; sys.path.insert(0, "similarity/scripts")
from add_fonts import add, e, mk, q, commit, MAOKEN
add(id, zh, en, cat, also, designer, year, lic, lic_url, home, weights, download=None, tags=(), foundry=None, rfn=False)
# no commit() — the main session runs all batches together
```
Read `similarity/scripts/add_fonts.py` first. Look at `similarity/sources.json` + `src/data/fonts.json` for 2–3 similar existing fonts as examples.

- `id`: lowercase-kebab, unique. Check it isn't already in sources.json and not used by another batch (prefix ideas: swei-, chill-, nano-, gen…).
- `cat`: one of song, hei, kai, handwriting, rounded, display. `also`: list of extra categories.
- `tags`: any of pixel, brush, cute, slanted, pinyin, fangsong (only when clearly true).
- `lic`: one of OFL-1.1, Apache-2.0, Arphic-1999, GPL-FE, GPL, IPA, MIT, Tsanger, Author-Free, GlyphWiki, CC-BY-SA, CC0-1.0, TW-OGDL, X11. If a font needs a license id not in that list (WTFPL, CC-BY-4.0, EPL-1.0, Unlicense…), use the SPDX id and list it in your report so the main session adds it.
- `rfn=True` when an OFL Reserved Font Name matches the font's own name, and for every IPA font (we rename inside our copies).
- `weights`: dict "300"/"400"/"700" → e(...). Take up to 3 weights (Light/Regular/Bold, or nearest) when a family has many; one weight fonts use their real weight (Light → "300", Bold → "700", else "400").
- `e(url, file, member=…, headers=…, ttcIndex=…, instance={"wght": 400}, repair=True)`: url = archive or font URL; file = unique output filename in fonts-src/; member = path/name inside .zip/.7z/.tar; ttcIndex for .ttc collections; instance for variable fonts.
- 猫啃网 zips: use `mk(zipname, member, file)` or e(url, …, headers=MAOKEN). Their OSS is slow: pre-download each archive with curl (with `-H "Referer: https://www.maoken.com/"`) into `fonts-src/_zips/<basename of the URL>`; fetch_fonts uses that cached copy.
- GitHub: prefer release assets (API: https://api.github.com/repos/<o>/<r>/releases/latest); else raw.githubusercontent.com files. Pick the SC / Simplified build when there are regional builds (SC > CN > TC/HK/JP).

## Check every font before listing it
Pre-download into fonts-src/_zips/, extract the chosen Regular file in Python (`similarity/.venv/bin/python`, fontTools + py7zr available) and count GB2312 hanzi coverage (6763 total). Keep fonts with ≥ 6,500; drop the rest and report them. Also confirm the font's internal name matches (maoken sometimes serves the wrong file).

## Report back
Short table: id, zh name, cat, weights, license id, GB2312 count, any problems; plus dropped fonts and why; plus any new license ids needed.
