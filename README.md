# OPSCAP / SYSCAP status reporting

The product's documents live in this repo. What each file holds is in CLAUDE.md. There is no product code here yet.

## Simplify the language of changed paragraphs

`scripts/simplify_docs.py` sends the paragraphs that changed since its last run to Claude, and writes back a plainer version of each one. It keeps headings, bold labels, IDs, italic names, numbers and test cases exactly as they are, and never rewrites spec.md's Vision or Glossary. If a rewrite breaks one of those rules, the script keeps the original and says why. It records what is done in `.simplify-state.json`, so commit that file with the documents.

It asks Claude through Claude Code, signed in with your claude.ai account, so it uses your plan and needs no API key. It needs Python 3.10 or later and Claude Code. It finds the `claude` program on your PATH, or the copy the Claude Code extension installs in VS Code, Cursor, Windsurf or Antigravity. If it can't find one, set `CLAUDE_CLI=<path to claude>` in a file named `.env` at the repo root. Git ignores `.env`.

To use the Anthropic API instead, add `--api` to each run, put `ANTHROPIC_API_KEY=<your key>` in `.env`, and install the SDK once:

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
