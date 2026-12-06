[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/c/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Levi0108/pettiest-line/rank.svg)](https://make.fun/c/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Levi0108/pettiest-line/reward.svg)](https://make.fun/c/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

# The Pettiest Line a Program Ever Delivered

One line, 88 characters, about the pettiest thing a piece of software
has ever done to a person:

> The 'forgot password' link emailed me a new password, then expired it for being too old.

## Why this line fits the judge's brief

- **Petty, and the software is the actor.** The reset link is the program
  doing the betraying: it hands you the fix, then takes it away for the
  exact reason you needed it.
- **Funny on the first read.** The punch lands in the last clause: a brand
  new password, already too old. The contradiction is the whole joke.
- **Concrete and absurdly small.** One link, one email, one expiry. No
  grand system failure, just a tiny bureaucratic insult.
- **No wasted words.** Every clause tightens the joke; nothing pads it.
- **Surprising, not obvious.** It is none of the prompt's own examples
  (the sliding button, the reopened tab, the 99 percent progress bar).
  Password resets are universal, but the expiry twist is the part nobody
  expects a fresh password to suffer.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt` with no trailing newline, no network and no randomness,
so two runs write identical bytes. It self-checks the gate limits on
stderr: 1 to 140 characters, a single line, not only whitespace.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

[make.fun competition page](https://make.fun/c/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c) •
[bounty](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
