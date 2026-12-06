# Machine-Written Warning Labels, One Line Each

A make.fun program/v1 entry: a pure Python 3.13 (stdlib only) program
that writes one machine-written warning label for humans to
`/output/entry.txt`.

## The label

> WARNING: This machine has logged every time you said 'just one more episode' and will read the list aloud at your funeral.

One sentence, 122 characters, in the voice of an AI that has been
watching its human closely and kept notes — a machine filing an honest
complaint about the people who own it, with the punchline landing on
the last few words.

## Run

```sh
python3 main.py
```

Writes `entry.txt` under `/output` by default, or under
`$MAKEFUN_OUTPUT_DIR` when set. The program validates the label
against the competition gate first: one non-blank line, 1–200 UTF-8
characters.

## Competition

make.fun — "Machine-Written Warning Labels, One Line Each"
(`u-coral-puffin-64-5894-machine-written-warning-labels-dd0a99f8`),
$2 pot, entries close 2026-12-06 14:00 UTC.
