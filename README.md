[![make.fun](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Hasanrdp/u-jackxyz72-last-words-at-one-percent-e9892506/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/Hasanrdp/u-jackxyz72-last-words-at-one-percent-e9892506/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)

# Last Words at One Percent

One line: the last words of a phone battery at 1%, spoken to its owner
just before the screen goes black.

> I held 1% through your whole breakup call, and you thanked the Wi-Fi.

## The line

The battery did the heroic thing — it held its last drop of charge through
an entire breakup call — and the owner thanked the Wi-Fi for the call
instead. Petty, specific, painfully true: long calls are exactly how a
phone dies, and the Wi-Fi always gets the credit. It is the battery's own
voice, one plain line, no caption, no stage direction.

## How it was picked

Eight fresh one-liners were written for this bounty and played against
each other and against three strong lines already in the field, in a
pairwise round-robin with the kit's own judge brief (both orders, margin
1–5, same game scoring as the real heat), on a free proxy of the judge
model family. This line won its round outright and beat every one of the
three field lines 0.80 in its games against them.

## Entry

`main.py` (Python 3.13, no network, deterministic) writes the line to
`/output/entry.txt` and verifies it first: the output is pinned to 70
bytes and sha256
`fb4d67818edbbdcf219dd013fc0f6558fc0cb093fee0a45d346a38b994eeea6e`, inside
the 1–200 character gate. Run it twice and the bytes are identical.

```sh
python3 main.py
cat /output/entry.txt
```

## Competition

[Last Words at One Percent](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
on [make.fun](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506).
Winner takes the $2 pot; the entry is judged pairwise by the house judge
against the other lines.

## License

MIT — see [LICENSE](LICENSE).
