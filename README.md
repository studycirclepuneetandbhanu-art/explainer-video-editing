# explainer-video-editing

Edits a phone-recorded maths explainer into a 1080x1920 Reel / Short: silence cuts, 1.5x speed,
board clean-up, lighting, Hindi-English captions, motion graphics, music and sound effects.

`engine/` is the reusable version and `videos/NN_name/spec.py` holds one video's captions, zooms and graphics.
`edit/` is the original one-off for the first video: Class 10 Statistics, missing frequencies (f₁ = 34, f₂ = 20).

## Finished files (`output/`)
- `missing_frequency_reel_66MB.mp4`: the reel, compressed to fit GitHub's 100 MB limit
- `description_hashtags.txt`: caption, titles, hashtags and pinned comment

- `NN_name_description.txt`: caption, hashtags, titles and pinned comment for each of the 10 later videos

The ten later reels are not stored here because of their size. The original footage and the full-quality 127 MB export are not in the repository. Keep your own copies.

## Rebuild one of the 10 videos
Put the original at `videos/NN_name/src.mov` and its audio at `a48.wav` (`ffmpeg -i src.mov -ac 1 -ar 48000 a48.wav`).
Run `edit/setup.sh` once and copy its `dl/` and `fonts/` folders into `engine/`, then:

```bash
bash engine/build.sh videos/03_lcm_hcf output/03_lcm_hcf.mp4 4
bash engine/check.sh output/03_lcm_hcf.mp4 /tmp/sheet.jpg
```

For a 1080x1350 (4:5) version put `FMT=45` in front of the build command; its camera moves are `SHOTS45` in `spec.py` (videos 06-10 have them).

In `spec.py`, `C` is the caption text per spoken section (leave a number out to cut it), `SHOTS` the zooms,
`gfx` the stickers and cards. Set `SPEED=1.5` for faster playback. `python videos/descriptions.py` rewrites the descriptions.

The on-screen "Board correction" in video 03 (b = ky) is there on purpose.

## Rebuild the first video
Put the original video at `edit/src.mov`, install `requirements.txt`, then:

```bash
bash edit/setup.sh
cd edit
python plan.py      # cuts and captions
python gfx.py       # graphics and sound cues
python audio.py     # voice clean-up
python mix.py       # music, effects, loudness
for k in 0 1 2; do python render.py $k 3 & done; wait
NODE_PATH=$(npm root -g) node shot.js ov part 0 1   # or split it: part 0 4 ... part 3 4
bash finish.sh      # writes output/missing_frequency_reel.mp4
```

## What to change where
| File | Controls |
|---|---|
| `edit/plan.py` | caption text, dropped sections, speed |
| `edit/gfx.py` | stickers, equation cards, highlights, follow sticker, sound cues |
| `edit/ov.html` | look of the graphics, title, channel name (logo is `edit/logo.png`) |
| `edit/cam.py` | zooms and camera moves |
| `edit/grade.py` | lighting, colour, sharpness |
| `edit/mix.py` | music and sound effects |

For a new video, run `vad.py` (finds speech) and `tr.py seg 0 1 hi` (transcribes), then update the captions,
cues and board positions, which are specific to this video.

The small "Board correction" note (135 and 165) is there on purpose.

## Covers (thumbnails)
`covers/data.py` has one row per video (hook, question, caption text); `python covers/render.py` writes the 1080x1920 covers to `covers/out/`.

`covers/page.py` builds `covers/page.html`, a phone page with the new caption and cover for each
reel already posted on Instagram (from `covers/reels.json`). Instagram's API cannot edit posted
reels, so these are copied in by hand.
