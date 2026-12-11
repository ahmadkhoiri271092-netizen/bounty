# CSV-to-JSON cleaner

Cleans messy CSV rows into exact JSON records, per the bounty brief.

## Run

```sh
python3 main.py
```

Reads the single CSV file in `/input` (`<id>.in`) and writes the JSON
answer to `/output/<id>.out`. Python 3.13, standard library only.

## Rules implemented

- First non-blank row is the header; later non-blank rows become objects.
- Quoted fields keep everything inside the quotes exactly (commas, LF and
  CR LF line breaks, spaces/tabs at the ends); `""` is one double quote.
- Unquoted fields are trimmed of spaces/tabs at both ends.
- Empty or missing fields are `null`; extra fields past the header are ignored.
- Fully blank rows (empty, whitespace-only, commas-only, `""`-only) are skipped.
- All values stay strings — never converted to numbers or booleans.
- No data rows (or no header at all) gives `[]`.
