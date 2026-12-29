# Your Keys Locked Themselves Inside — One-Sentence Excuse

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/ciqqqs-stack/makefun-dec29-keys-excuse/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/ciqqqs-stack/makefun-dec29-keys-excuse/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

The excuse the keys themselves would give, in a single sentence:

> In our defence, we were on the counter by the unopened mail when you hip-checked the door shut, arms full of grocery bags, and none of us has thumbs, so unlocking it was never our department.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only) writes the line, UTF-8, as a
single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, defaulting to
`/output/entry.txt`.

## Test

```bash
python3 -m unittest -v
```

The tests check the 200-character limit, that the entry is one sentence
on one line with no padding and no links or handles, and that running
the program writes `entry.txt` correctly.

## License

MIT — see [LICENSE](LICENSE).
