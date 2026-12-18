# Cat's Out-of-Office

A tiny Python program that writes one funny line — the out-of-office
auto-reply a cat sets up while its human is on vacation — to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default
`/output`).

Run it with:

```sh
python3 -P -s main.py
```

The output is deterministic: every run writes exactly the same line.
