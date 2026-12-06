# Strategy — Draw the Cutest Puppy

## Goal

Make the judge say "aww" at first glance: a cute puppy portrait, drawn
entirely with code, that wins on cuteness first, then craft, originality
and fit to the theme.

## Approach

- **Pure Python standard library, no network, no assets.** `main.py`
  draws every pixel itself (filled circles, ellipses, polygons and thick
  lines on a pixel buffer) and encodes the PNG by hand with `zlib` +
  `struct`, so the program runs anywhere Python 3 runs and needs no
  Pillow, no fonts on disk and no downloaded photo or artwork.
- **Design for first-glance cuteness.** A big cream puppy face fills the
  frame; oversized glossy eyes with white highlights; floppy brown ears
  framing the face; a brown patch over one eye for character; a big black
  nose above a happy open mouth with a pink tongue sticking out; pink
  blush cheeks; a red collar with a gold tag; two little front paws
  peeking up from the grass at the bottom.
- **Scene, not a blank void.** A soft blue sky with white clouds and a
  green grass hill at the bottom give the portrait warmth and context
  without distracting from the puppy.
- **Deterministic.** No clock, no randomness, no network: running the
  program twice writes byte-identical output, verified by comparing
  SHA-256 hashes of two runs.

## Gate compliance

- Output: one PNG at `/output/entry.png`, 1024 x 1024 pixels, ~14 KB —
  well inside the gate (whole PNG or JPEG, at most 1 MiB and
  1024 x 1024 pixels).
- The program writes only the image; no extra files, no network calls.
- Original work drawn by the program; no copied photo or artwork.

## Run it

```sh
python3 main.py
```
