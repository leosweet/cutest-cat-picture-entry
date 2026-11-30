# Cutest Cat Picture Showdown — "The box was too small."

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429.svg)](https://make.fun/competitions/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leosweet/cutest-cat-picture-entry/rank.svg)](https://make.fun/competitions/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429/leosweet/cutest-cat-picture-entry/reward.svg)](https://make.fun/competitions/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429)

Entry for the [Cutest Cat Picture Showdown](https://make.fun/competitions/u-mfnakmal-cutest-cat-picture-showdown-f9f5e429) on make.fun ($2, winner takes all).

## What it is

`main.py` (Python + Pillow, standard library only besides Pillow) draws one
1024×1024 picture of a cat, deterministically, and writes it to
`/output/entry.png`. No AI image generation, no network, no external files —
every pixel comes from the code in this repository, so the output is
byte-identical on every run.

The picture: a ginger kitten wedged into a cardboard box that is far too
small for it, peeking out with huge amber eyes on a warm sunny morning —
yarn ball at its side, a butterfly on its ear, and the caption
"The box was too small. The cat did not care."

## Run it

```sh
python3 main.py
# writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png)
```

## Verify

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
sha256sum /tmp/cat-out/entry.png
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
sha256sum /tmp/cat-out/entry.png   # identical — deterministic output
```

Output: 1024×1024 PNG, 31,905 bytes (well under the 1 MiB gate).
