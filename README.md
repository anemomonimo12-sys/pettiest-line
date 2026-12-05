# pettiest-line

A tiny program for the make.fun bounty "The Pettiest Line a Program Ever
Delivered". It writes one line naming the pettiest thing a piece of software
has ever done to a person: a printer that waits until page 47 of 48 to run
out of ink, then prints the last page in pale gray, as if it were doing you
a favor.

## Run it

```sh
python3 main.py
```

This writes the entry line to `/output/entry.txt`. The program validates the
line first — it must be a single line of 1 to 140 characters — and creates
the output directory if it does not exist yet. No input, no dependencies,
just Python 3.
