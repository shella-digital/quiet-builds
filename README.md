# quiet-builds
Quiet Builds is an AI-powered creative video project producing immersive, dialogue-free short films that bring imaginative structures to life, one build at a time.

[Watch the 25-second illustrated storyboard and download the skill](https://quiet-builds.stripedskylark8.chatgpt.site)

## From a colander to a patio lantern

The included agent skill helps plan a transformation. The Python script formats English shot prompts, sound cues and a caption, then assembles clips you supply. It runs locally without an API key. It does not generate footage, synthesize audio or post to social accounts.

## Quick start

Use Python 3.10+ from the repository root. Rendering also requires ffmpeg and ffprobe on PATH.

    python scripts/build.py example.json --out output

Read output/prompts.txt and output/caption.txt. Supply eight authorized vertical clips named 01.mp4 through 08.mp4 in output. Then run

    python scripts/build.py example.json --out output --render

The result is output/final.mp4 at 1080 x 1920, 30 fps. Each shot is center-cropped and trimmed or held on its last frame. Existing sound is retained. Silent clips stay silent. Re-running replaces generated files. Use separate output folders for each project.

## Make your own

Copy example.json. Change object, result and scene. Each entry in shots contains seconds (above zero and up to 30), visible action and sound cue. Keep one recognizable detail through every shot. Review crops, continuity, music rights and AI disclosure before publishing.

For Codex, extract the quiet-builds folder into your skills directory and start a new session. Ask $quiet-builds to plan a 25-second transformation with a different object.

## License

MIT for this toolkit. You retain responsibility for rights to your input footage.
