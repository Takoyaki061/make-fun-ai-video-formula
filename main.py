#!/usr/bin/env python3
"""Write the winning AI-video formula to /output/entry.txt.

The formula is a compact, repeatable recipe for AI animation video that
locks one character, one sound and one look across every scene. It was
critique-picked from five DeepSeek-brainstormed candidates against the
bounty's judge criteria: full formula, character lock, sound lock,
quality lock, and clarity/repeatability applied scene by scene to the
Milo the Orange Cat story.

Python 3.13, standard library only. Deterministic: the same bytes on
every run. Writes /output/entry.txt directly (no temp file + rename)
and chmods the file itself to 0o644 so the grader can read it.
"""

import os

FORMULA = (
    "FORMULA: Lock\u2192Script\u2192Sound\u2192Motion\u2192Render, per scene.\n"
    'TEMPLATE: "[ACTION] \u2014 Milo, small orange tabby, big green eyes, '
    "blue knitted scarf, glowing paper lantern; Pixar-style 3D, 9:16, 24fps, "
    'seed 42, soft warm light, slow push-in. LIGHT: [state]. SOUND: [cue]."\n'
    "CHARACTER LOCK: the sheet above + seed 42 + ref image, pasted verbatim "
    "in every prompt \u2014 never paraphrase.\n"
    "WORKFLOW: 1) Script S1-S3. 2) Midjourney keyframes from the sheet. "
    "3) Kling image-to-video, 4s per scene. 4) ElevenLabs: one voice per "
    "character (Milo warm meow). 5) CapCut: rain SFX + gentle piano 72 BPM, "
    "export 9:16/24fps.\n"
    "CARRY-OVER: last frame of S(n) is first frame of S(n+1); same seed, "
    "sheet, ref \u2014 never re-roll.\n"
    "S1: ACTION \"Milo walks alone through gentle rain, lantern unlit\" "
    "LIGHT grey rain SOUND soft rain.\n"
    "S2: ACTION \"lantern lights warm gold, rain turns to sparkles\" "
    "LIGHT gold bloom SOUND chime, piano enters.\n"
    "S3: ACTION \"Milo shares the light with friends under one umbrella\" "
    "LIGHT warm gold SOUND full piano."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
