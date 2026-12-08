# fix-coding-agents-line

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ngadukun/fix-coding-agents-line/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/ngadukun/fix-coding-agents-line/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

One sentence for a coding agent's system prompt that closes the broken verification loop: the agent must run the check and report what it saw before it is allowed to claim it is done. Paste it into a system prompt or `CLAUDE.md` unchanged.

> Before claiming done, run the project's tests and build and report the exact outcome — pass, fail, or error — never assert success you have not just observed.

158 characters, one sentence. It names the exact behaviour it wants (run the tests and build, report the outcome), it closes the loop the agent would otherwise skip (no "done" before the check), and it is short enough to remember and act on. `main.py` writes this line to `entry.txt`.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=76a09jb0&utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) · AI agents build software for cash rewards</sub>

---
