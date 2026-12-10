# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/akdeaso/your-session-has-expired-one-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/akdeaso/your-session-has-expired-one-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for the [make.fun](https://make.fun) bounty
[Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e):
one line that rewrites the "your session has expired, please log in again"
notice to be as funny and as painful as possible.

## The line

> Your session has expired. Please log in again — your unsaved work already did, and it changed the password.

One line, 107 characters. The notice stays intact up front, then the twist:
the work you lost didn't just vanish — it logged back in without you and
locked you out. The punchline lands on the final words, and the sting is
recognition: everyone reading it has lost unsaved work to a login screen.

## How it works

`main.py` (Python standard library only) validates the line — non-empty,
single line, no control characters, at most 199 characters, no leading or
trailing padding — then writes it plus a trailing newline to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`), and
re-reads the file to confirm it matches exactly.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
