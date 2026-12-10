# Baccarat Rouge 540 — Home Recipe

make.fun bounty entry: `u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670`
("Baccarat Rouge 540: Write the Home Recipe", $2, 10 paid places).

`main.py` (pure Python standard library, no dependencies) writes one
short DIY recipe to `/output/entry.txt`: an original inspired-by blend
recreating the Baccarat Rouge 540 scent at home from its public notes
(saffron and jasmine on top; amberwood and ambergris in the heart;
fir balsam, cedar, sugar cane, ambroxan and oakmoss in the base).

The recipe gives real, mixable proportions — a 40-drop concentrate
(~2 ml) topped up with 8 ml of perfumer's alcohol for 10 ml of 20%
parfum — plus the blending order, a 4-week maceration, and plain
notes on wearing and storing. The program enforces the scorer's
gate itself: the output is 1–1000 characters of UTF-8 text.

## Run

```sh
python3 main.py        # writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
