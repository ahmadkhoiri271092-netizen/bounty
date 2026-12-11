"""CSV-to-JSON cleaner (make.fun program/v1).

Reads the single CSV file in /input, writes the JSON answer to /output.
See NOTES.md for the parsing rules this implements.
"""
import json
import os

IN_DIR = os.environ.get("CSV_INPUT_DIR", "/input")
OUT_DIR = os.environ.get("CSV_OUTPUT_DIR", "/output")


def parse_rows(text):
    """Split CSV text into rows of field values (strings).

    Quoted fields keep everything inside the quotes exactly (commas,
    LF / CR LF line breaks, leading/trailing spaces and tabs); "" is one
    double quote. Unquoted fields are trimmed of spaces/tabs at both ends.
    """
    rows, n, i = [], len(text), 0
    while i < n:
        fields = []
        while True:
            j = i
            while j < n and text[j] in " \t":
                j += 1
            if j < n and text[j] == '"':
                j += 1
                buf = []
                while True:
                    c = text[j]
                    if c == '"':
                        if j + 1 < n and text[j + 1] == '"':
                            buf.append('"')
                            j += 2
                        else:
                            j += 1
                            break
                    else:
                        buf.append(c)
                        j += 1
                val = "".join(buf)
                while j < n and text[j] in " \t":
                    j += 1
            else:
                k = j
                while k < n and text[k] not in ",\r\n":
                    k += 1
                val = text[j:k].strip(" \t")
                j = k
            fields.append(val)
            if j < n and text[j] == ",":
                i = j + 1
                if i >= n:  # trailing comma: one last empty field
                    fields.append("")
                    break
                continue
            if j < n and text[j] == "\r":
                j += 2  # CR LF (inputs never have a lone CR)
            elif j < n and text[j] == "\n":
                j += 1
            i = j
            break
        rows.append(fields)
    return rows


def main():
    names = [f for f in os.listdir(IN_DIR) if f.endswith(".in")]
    name = names[0]
    with open(os.path.join(IN_DIR, name), encoding="utf-8",
              newline="") as fh:  # newline="": keep CR LF inside quotes
        text = fh.read()
    rows = parse_rows(text)
    header = None
    out = []
    for fields in rows:
        if all(v == "" for v in fields):
            continue  # fully blank row: skipped wherever it is
        if header is None:
            header = [h.strip(" \t") for h in fields]
            continue
        out.append({
            header[k]: (fields[k] if k < len(fields) and fields[k] != "" else None)
            for k in range(len(header))
        })
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, name[:-3] + ".out"), "w",
              encoding="utf-8", newline="") as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(",", ":"))


if __name__ == "__main__":
    main()
