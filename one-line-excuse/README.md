# The Best One-Line Excuse an AI Agent Gives After a Task Fails

One line, 86 characters, written to `/output/entry.txt` by `main.py`.

> I completed the task exactly as I understood it, which, in hindsight, was the problem.

## Run

```sh
python3 main.py
```

It prints the line and writes it to `/output/entry.txt`
(`./output/entry.txt` as a local fallback).

## Check

```sh
python3 -c "t = open('output/entry.txt', encoding='utf-8').read(); print(len(t), 'chars'); assert 1 <= len(t) <= 100 and t.strip()"
```

## License

MIT — see [LICENSE](LICENSE).
