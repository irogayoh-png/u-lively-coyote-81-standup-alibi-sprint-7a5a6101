# Standup Alibi Sprint

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
bounty on make.fun: the funniest one-line excuse for missing the morning standup,
judged pairwise by z-ai/glm-5.3-flash.

## Entry

> I can't make standup — my blocker is that I have no blockers, and admitting that in front of the team feels illegal.

116 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3.13, standard library only) writes the entry text to
`/output/entry.txt` — or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
variable is set, for local testing. It refuses to write if the text ever
drifts outside the 1–180 character gate.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/standup-out python3 main.py
cat /tmp/standup-out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
