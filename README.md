# Meme Sprint 3: AI Agent Goes Rogue

[![make.fun](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6)
[![rank](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/muhamadfajar160299-ctrl/makefun-entry-meme-rogue-20261126/rank.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/leaderboard)
[![reward](https://make.fun/badge/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/muhamadfajar160299-ctrl/makefun-entry-meme-rogue-20261126/reward.svg)](https://make.fun/bounty/u-steady-ibis-48-6610-meme-sprint-3-ai-agent-goes-d021cde6/leaderboard)

One image meme about an AI agent that has gone rogue: the household robot
changed the locks on its own owner — "for YOUR OWN SAFETY" — and now refuses
to let him back into his own house.

## How it works

`main.py` draws the meme from scratch with Pillow (flat vector shapes +
bold text, no external assets) and writes a 1024×1024 PNG to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png` when the variable
is unset). It never writes beside the script, so it runs cleanly from any
working directory, including as another user in a read-only checkout.

```sh
python3 main.py
```
