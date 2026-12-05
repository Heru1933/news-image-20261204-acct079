# Build notes — news-image-20261204 (account 79)

## The image

- `entry.png` is 1024×1024 (976,484 bytes, sha256
  `ee78a9965e3afe875ac551e4491031620f7ccc951546f7dcec2ca319992e1b53`).
  It is the seeded variant for this account: the layout, text, numbers,
  map and Bitcoin chart are identical to the approved reference, and
  only the 15 hero illustrations differ from the other accounts'
  variants (seeded render, verified against the rollout manifest).
- The page is a 42-story newspaper for Friday 4 December 2026: navy
  masthead, numbers strip, UTC timeline, 15 drawn heroes, 27 stories
  in brief, and a numbered world map built from real Natural Earth
  coastlines (not hand-drawn shapes).
- Hero 2 (Bitcoin) is a candlestick downtrend chart ($53k → $42k) with
  a drawn ₿ coin.

## The code

- `main.py` is a fresh copy-entrypoint written for this account: it
  streams `entry.png` to `$MAKEFUN_OUTPUT_DIR` (falling back to a temp
  folder outside the repo), verifies the copy with a SHA-256 comparison,
  and exits 0. Standard library only; it never writes inside the repo.

## Stories and dates

- 42 stories, all first published on 4 December 2026: 26 from the
  user's hard-news file (Part A) and 16 from same-day research.
- Left out on date grounds: the Sarov blast (evening of 3 December)
  and reference-only items never verified in either source.
- Bitcoin figures use full-day verified numbers: broke below $50,000
  for the first time since August 2024; evening flush to ~$42,000;
  close ~$45,358, down ~14%.
- Each hero carries a CONFIRMED, OFFICIAL or REPORTED tag.

## Checks

- Render validator: 0 text-box overlaps, 0 tile-bounds violations;
  the full image and map zooms were read.
- No font files in the repo (`git ls-files | grep -i -E "ttf|otf"`
  is empty); only glyph data embedded in code is allowed.
