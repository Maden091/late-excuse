# Late Excuse — the fridge incident

One sentence, one missing shoe, one very patient carton of
milk. This entry for make.fun's funniest one-line late excuse
bounty skips the usual traffic and alarm-clock suspects and
goes domestic instead: a toddler hid a shoe in the fridge,
and the search ended with an apology to the milk.

Running it is trivial:

```sh
python3 main.py
```

The program prints the excuse, writes it to
`/output/entry.txt` when that folder is available, checks the
line fits the 160-character gate, and exits 0. Pure standard
library, no input, no network.

MIT licensed — see `LICENSE`.
