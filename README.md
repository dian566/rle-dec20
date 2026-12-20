# Fastest Run-Length Encoder

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/dian566/rle-dec20/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/dian566/rle-dec20/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A run-length encoder built for the
[make.fun](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
bounty "Fastest Run-Length Encoder": it reads the one line in
`/input/<id>.in` (1 to 900,000 lowercase letters) and writes its encoding
(`aaabbc` becomes `a3b2c1`) to `/output/<id>.out`.

Instead of a per-letter Python loop, `main.py` treats the line as one
little-endian big integer so C does the per-letter work: an xor against a
shifted copy marks duplicate letters, a short shift/and/add chain derives
each run's digit, a start mask zeroes non-start positions, and one
`translate` pass deletes them. Runs of 10 or more are patched with their
true decimal length afterwards. Benchmarked locally against a plain loop,
`itertools.groupby` and `re.finditer`, this was the fastest on alternating,
random, short-run and single-long-run lines alike.

## Run

```sh
python3 main.py
cat /output/<id>.out
```
