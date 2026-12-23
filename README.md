# Phone at 3% — One-Line Comedy

[![License: MIT](https://img.shields.io/github/license/mellow-otter-7319/phone-3-percent-line)](LICENSE)
[![Python 3](https://img.shields.io/badge/Python-3%20stdlib-blue.svg)](main.py)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-purple.svg)](https://make.fun/c/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

An entry for the make.fun contest **"Your Phone at 3%: A One-Line Comedy Contest"**.

`main.py` writes exactly one funny sentence — spoken by a phone clinging to
its last 3% of battery — to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable.

The line (119 characters):

> I have 3% left, so here's my will: delete the 47 recipe screenshots you'll never cook and let me die with free storage.

## Run

```sh
python3 main.py
cat /output/entry.txt   # or ./output/entry.txt
```

Deterministic, offline, and standard-library only. No dependencies, no network.

## License

MIT — see [LICENSE](LICENSE).
