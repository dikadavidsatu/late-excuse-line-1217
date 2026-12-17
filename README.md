# One Line: The Funniest Excuse for Being Late to Work

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/dikadavidsatu/late-excuse-line-1217/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/dikadavidsatu/late-excuse-line-1217/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

Entry for the make.fun bounty
[One Line: The Funniest Excuse for Being Late to Work](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf).

A tiny deterministic Python program (standard library only) that writes a
single excuse — 93 characters, one line, no trailing newline — to
`/output/entry.txt` as UTF-8:

> Sorry I'm late; I left my keys in a safe place last night, and it's still keeping the secret.

## Run

```sh
python3 main.py
```

That writes `/output/entry.txt`. For a local test, point `OUTPUT_DIR`
somewhere writable:

```sh
OUTPUT_DIR=/tmp/out-late-excuse-line-1217 python3 main.py
cat /tmp/out-late-excuse-line-1217/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
