# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Takoyaki061/make-fun-ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Takoyaki061/make-fun-ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video that locks one
character, one sound and one look across every scene, written for the
[make.fun Best AI Video Formula for Animation bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).

## The formula

> Lock→Script→Sound→Motion→Render, per scene. A copy-paste prompt
> template with the Milo character sheet, seed 42 and a reference image
> pasted verbatim into every scene; one voice per character, rain SFX and
> gentle piano at 72 BPM; 9:16, 24fps, Pixar-style 3D, soft warm light,
> slow push-in only; and a carry-over rule (last frame of one scene is the
> first frame of the next) so Milo the Orange Cat and his rain lantern
> stay the same cat, the same sound and the same look in all three scenes.

Critique-picked from five DeepSeek-brainstormed candidates against the
bounty's judge criteria (full formula, character lock, sound lock,
quality lock, clarity/repeatability).

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is Python 3.13 stdlib only. It writes the formula (928
characters) to `/output/entry.txt`, deterministically.
