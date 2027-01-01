# explainer-video-editing

Edits a phone-recorded maths explainer into a 1080x1920 Reel / Short: silence cuts, 1.5x speed,
board clean-up, lighting, Hindi-English captions, motion graphics, music and sound effects.

First video: Class 10 Statistics, missing frequencies (f₁ = 34, f₂ = 20).

## Finished files (`output/`)
- `missing_frequency_reel_66MB.mp4`: the reel, compressed to fit GitHub's 100 MB limit
- `description_hashtags.txt`: caption, titles, hashtags and pinned comment

The original footage and the full-quality 127 MB export are not in the repository. Keep your own copies.

## Rebuild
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
