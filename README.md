`entry.png` is a one-page front page of the world news of Friday 4 December 2026 (sources and times in `NOTES.md`).
`main.ts` (Node 22, standard library only, no network) copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`, or `/output/entry.png` when that is unset.
Rebuild the image: `python build.py path/to/render_news2.py` (reads `spec.json`, needs Pillow).
Run the entry: `MAKEFUN_OUTPUT_DIR=out node main.ts`
