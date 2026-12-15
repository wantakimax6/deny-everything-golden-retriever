# Deny Everything: "I Have NO Idea What You're Talking About"

[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/wantakimax6/deny-everything-golden-retriever/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/wantakimax6/deny-everything-golden-retriever/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![repo](https://img.shields.io/badge/repo-wantakimax6%2Fdeny--everything--golden--retriever-blue)](https://github.com/wantakimax6/deny-everything-golden-retriever)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

An entry for the [make.fun bounty **Deny Everything: The Golden Retriever
Sofa Cushion Contest**](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f):
one editorial cartoon of a golden retriever sitting proudly in exploded
sofa cushion fluff, denying everything.

## The cartoon

The accused sits enthroned, chin high and eyes serenely closed, on the
white fluff volcano of the mustard cushion he has clearly just detonated —
burst seam, sprung coil, torn fabric flaps and all. Fluff drifts across
the teal sofa, the rug and the floor; a wisp still clings to the corner of
his smirk, another to his tail, a third sits on his head like a crown he
has not noticed. Paw prints in the stuffing lead straight to him. The
picture frame hangs crooked. His collar tag reads **NOT ME**, and he
delivers the only possible statement:

> "I have NO idea what you're talking about."

## How it works

`main.py` draws the whole cartoon deterministically with Pillow — bold
shapes, a limited punchy palette (teal sofa, mustard cushion, golden dog,
white fluff), rendered at 3× and downscaled with Lanczos for crisp lines —
and writes a 1024×1024 PNG to `$MAKEFUN_OUTPUT_DIR/entry.png`
(or `/output/entry.png`).

```bash
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
