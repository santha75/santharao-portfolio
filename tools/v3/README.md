# v3 build scripts

`index-v3.html` and `assets/js/main-v3.js` are **generated** from `index.html` and `assets/js/main.js`. Edit the originals, then rebuild:

```bash
python tools/v3/make_v3.py tools/v3/imgmap.json
```

- `make_v3.py`: applies every v3 change (copy fixes, work split, freelance cards, case-study links, accessibility fixes) to fresh copies of the originals. Each replacement asserts it matched exactly once, so a changed original fails loudly instead of silently.
- `optimise.py`: converts the images the page uses to WebP under `assets/img/v3/` and writes `imgmap.json` (old path → new path).
- `bcshots.py`: crops and resizes the Brightcone case-study screens from `D:\downloads` (and blurs personal emails on the approvals screen).

The case-study pages (`case-*.html`, `assets/css/case.css`, `assets/js/case.js`) are hand-written, not generated.
