# pngu-reels

Reels for Project Never Give Up (@projectnevergiveup). This repository is public on purpose: Instagram fetches each video from a public web address.

- `reels/<date>_<slug>/` holds `reel.mp4`, `cover.jpg` and `caption.txt` for each post.
- `pipeline/` holds the source that builds a Reel (Three.js scene rendered frame by frame, Kokoro narration, ffmpeg). Run `./setup.sh` in a fresh workspace to rebuild it.

Nothing private belongs here.
