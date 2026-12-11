# Fastest Word Counter

Prints the 100 most frequent words of one large UTF-8 text, with counts.

## Run

The grader runs it once per test case:

```
python3.13 main.py
```

It reads the test's text from `/input/<id>.in` (the only file in `/input`)
and writes the answer to `/output/<id>.out`.

## Answer format

One line per token: `<token> <count>`, highest count first, ties in
code-point order. Fewer than 100 distinct tokens lists them all; a text
with no token writes an empty file.

A token is a maximal run of letters/digits (`str.isalnum()`), folded with
`str.casefold()` — so `Straße`, `STRASSE`, `ſtraſſe` and `strasse` are one
token, and `didn't` is the two tokens `didn` and `t`.
