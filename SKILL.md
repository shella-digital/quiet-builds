---
name: quiet-builds
description: Plan original silent upcycling shorts for overseas audiences, generate English video prompts and social copy, and assemble numbered clips with FFmpeg.
---
Ask for an object and outcome only if no topic is supplied. Design an original transformation with one visible action per shot. Write a JSON file following example.json, changing all action and sound cues to match the project. Keep durations positive and total 20–30 seconds. Include a distinctive visual detail preserved from the first shot to the reveal. Avoid copying existing creators or presenting speculative builds as tested instructions.
Run python scripts/build.py PATH_TO_JSON --out PROJECT_DIR from the skill directory. Read the resulting prompts and caption. Use available authorized video generation tools if configured, otherwise explicitly report missing source clips. Seek permission before paid generation. Save approved vertical clips as 01.mp4 onwards in PROJECT_DIR. Check hands, continuity, framing and audio rights. Run the same command with --render. Review final.mp4 for timing, crops and sound. Report paths and missing steps. Do not publish without explicit authorization.
