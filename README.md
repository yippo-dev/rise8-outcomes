# OPSCAP / SYSCAP status reporting

The product's documents live in this repo. What each file holds is in CLAUDE.md. There is no product code here yet.

## Simplify the language of changed paragraphs

`scripts/simplify_docs.py` sends the paragraphs that changed since its last run to Claude, and writes back a plainer version of each one. It keeps headings, bold labels, IDs, italic names, numbers and test cases exactly as they are. If a rewrite breaks one of those rules, the script keeps the original and says why. It records what is done in `.simplify-state.json`, so commit that file with the documents.

Set it up once, with Python 3.10 or later. Put your Anthropic API key in a file named `.env` at the repo root, as the line `ANTHROPIC_API_KEY=<your key>`. Git ignores `.env`, so the key is never committed. A key already set in your environment wins over the file.

```
python -m venv .venv
.venv/Scripts/python -m pip install -r scripts/requirements.txt
```

Mark today's text as done the first time, so only later changes are sent:

```
.venv/Scripts/python scripts/simplify_docs.py --init
```

Then, after editing spec.md, backlog.md or discovery.md:

```
.venv/Scripts/python scripts/simplify_docs.py --dry-run
.venv/Scripts/python scripts/simplify_docs.py
git diff --word-diff
```

`--dry-run` lists the paragraphs it would send, without calling Claude. Name files to limit the run, such as `scripts/simplify_docs.py backlog.md`. `--all` simplifies every paragraph, not only the changed ones. Review the diff and the lines marked "check:" before committing.
