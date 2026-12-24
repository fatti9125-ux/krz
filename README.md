# krz

The `krz` Claude Code skill: painted historical-explainer animation direction, derived from a frame-level study of the Rekohu reference clips.

- `.claude/skills/krz/SKILL.md`: the skill (rules, workflows, guardrails)
- `.claude/skills/krz-painted-history/`: a separate skill for illustrated films on parchment, with an every-frame study of the Royal Intervention reference (see its own README)
- `.claude/skills/krz/references/`: style bible, measured timing, templates T1–T8, clip catalog
- `.claude/skills/krz/scripts/`: frame metrics, contact sheets and filmstrips, camera/parallax measurement, audio envelope cues
- `reference_analysis/`: manifest, progress, per-frame index (`frames.csv`, 18,720 rows), `events.csv`, `audio_cues.csv`, 26 clip analyses, playbook, evidence crops, raw measurements
- `production/shot_plan.md`: shot cards for the sample pilot
- `production/output/Lantern_Isle_krz_pilot.mp4`: 54 s sample pilot (1920×1080, 24 fps), an original fictional story in the painterly style
- `production/pilot/`: editable source for the pilot. It contains:
  - a procedural painting toolkit (`pt.py`)
  - characters with eye rigs (`characters.py`)
  - the scenes (`scene_coast.py`, `scenes2.py`)
  - the VO-driven timeline (`cues.py` → `production/cues.json`)
  - the renderer (`render.py`) and the audio stems (`audio.py`)

Rebuild the pilot:

```bash
pip install numpy pillow scipy opencv-python-headless
apt-get install -y espeak-ng mbrola mbrola-en1   # scratch VO only; swap in a recorded VO
mkdir -p vo   # then one wav per line of production/pilot/script.json, e.g.:
espeak-ng -v mb-en1 -s 128 -p 42 -g 2 -w vo/V1.wav "For three hundred years, the keepers of Lantern Isle watched the sea."
python3 production/pilot/cues.py vo
python3 production/pilot/render.py vo video.mp4
python3 production/pilot/audio.py vo stems/
ffmpeg -i video.mp4 -i stems/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 21 -c:a aac -b:a 192k pilot.mp4
```

The reference videos themselves are not committed.
