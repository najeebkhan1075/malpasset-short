# Malpasset Dam — Modal render plan

Account: **najeebkhan1075**, Modal Starter plan, **$30/month free credit** (renewed monthly, $0 plan).
User rule (standing, 2026-12-05): **NEVER pay anything.** Only the free $30/month
credit. If any step asks for payment, stop that step. The workspace budget cap
is locked to $30 (2026-12-05), so usage above $30 is blocked, not billed.

## Why Modal for Malpasset Dam
- The app pattern is proven on Mississippi (2026-12-05): image with Node 24,
  Chrome Headless Shell + full Chrome system-lib set (the libnss3 fix),
  cpu=8 / memory=16384 right-sized, measured 6.47 s/frame at that size,
  modelled ~$1.35 for a 1987-frame video — under the $2 cap and the locked
  $30/month free credit. Modelled cost must stay under ~$2 for this video.
- One video per platform at a time: Malpasset Dam is Modal's video;
  Molasses is GitHub, Halifax is Kaggle. Do not disturb them.

## How the render runs (resilient, per the user rule: not one frame wasted)
1. **Project source**: this folder pushed to the public GitHub repo
   `najeebkhan1075/malpasset-short` (cloned inside the Modal image).
2. **Image**: Node 24, ffmpeg, Chrome Headless Shell
   (`npx remotion browser ensure`), Remotion 4.0.340, React 18.3.1, three 0.167.1.
   See `modal/modal_app.py` for the exact image + function definitions.
3. **Per-frame save (the no-waste rule)**: render with
   `remotion/scripts/render-frames.mjs` to one JPEG per frame on the
   `malpasset-frames` Volume, in 50-frame chunks, 3 at a time
   (staggered). Only missing frames are rendered — never re-render a
   finished frame. A 1-minute watchman function reads progress.json.
4. **Stitch + mux**: image2 demuxer with `-framerate 30` BEFORE `-i`
   (the Mississippi concat bug produced 25 fps / truncated ending), mux
   `audio/mix.wav` WITHOUT `-shortest`, run `short_qa.py`, verify
   1440x2560 / 30 fps / 1987 frames / 67.6 s. If the Modal stitch blocks,
   download frames via `zip_frames` and finish the encode/mux locally.

## Commands
```bash
modal deploy modal/modal_app.py
modal run modal/modal_app.py::render_range --a 0 --b 49    # 50-frame test FIRST
modal run modal/modal_app.py::render_range --a 50 --b 99   # then per-chunk, 3 at a time
modal run modal/modal_app.py::stitch_and_mux
modal volume get malpasset-frames malpasset-final.mp4 .
```
Modal CLI: `~/workspace/mississippi-short/modal/.venv/bin/modal` (not on PATH).
Token saved in `~/.modal.toml` (profile najeebkhan1075). Do NOT log anything out.
