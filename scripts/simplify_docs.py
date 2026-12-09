"""Simplify the language of the paragraphs that changed since the last run.

Each document is split into blocks: runs of lines between blank lines. A
block whose hash is in .simplify-state.json is done. Every other block is
sent to Claude with the rest of its section as context, checked against the
format rules, and written back. Headings, rules, code fences, tables and
test cases are never rewritten: test cases are copied between an epic and
its items, so the two copies must stay identical. Nor are the sections in
KEEP_SECTIONS: the glossary defines the terms every document uses, and only
the product owner and leadership change the vision.

    python scripts/simplify_docs.py --init backlog.md    # mark today's text as done
    python scripts/simplify_docs.py                      # simplify what changed since
    python scripts/simplify_docs.py --dry-run            # list what would be sent

It asks Claude through Claude Code, signed in with your claude.ai account.
With --api it uses the Anthropic API and ANTHROPIC_API_KEY instead.
"""

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE_FILE = ROOT / ".simplify-state.json"
DEFAULT_FILES = ["backlog.md", "discovery.md", "spec.md", "test-cases.md"]
KEEP_SECTIONS = {"## Vision", "## Glossary"}
MODEL = "claude-opus-5-5"

PROTECTED_TERMS = [
    "OPSCAP", "SYSCAP", "FMC", "PMC", "NMC", "Standby", "reportable", "reporter",
    "watch officer", "subscriber", "published dataset", "draft", "unit page",
    "job aid", "Warp Core", "Warp Core Secret", "NIPR", "SIPR", "Maven", "Foundry",
    "Palantir", "NOFORN", "low-code", "Action", "Function", "layout group",
    "squadron type", "probe", "upkeep", "spike", "validation case", "test case",
    "baseline", "timing standard", "product owner", "platform owners", "CFC",
    "CSpOC", "NSDC", "HQ", "S9LA", "Rise8",
]
QUALIFIERS = ["only", "unless", "until", "never", "at most", "at least", "exactly",
              "no more than", "must"]

SYSTEM_PROMPT = """You simplify the language of a product team's working documents without changing their structure, meaning or any fact. A busy person should be able to read each paragraph once and understand it.

The team builds a product in which military space units publish their operational status once (OPSCAP, operational capability, and SYSCAP, system capability), and other commands read that published data in their own tools. The team copies these documents, one section at a time, from a markdown preview into Palantir Foundry and Jira, so the formatting must survive that copy exactly.

You get one section for context and some blocks from it to rewrite. Rewrite only those blocks. Return every block you were given, in full.

What to change:
- Split long sentences. Aim for one idea per sentence and under about 25 words.
- Replace chains of nouns with verbs and plain words. Say "because" and "so" instead of stacking clauses.
- Use active voice and say who does what.
- Cut filler and repetition within the block. Keep every fact.
- Prefer common words: "use" not "utilise", "before" not "prior to".
- If a block is already plain, return it unchanged.

What must not change:
- Keep the same number of lines. Each line stays one line, with the same bullet or number marker at its start. Never add blank lines, merge lines or split a line into two.
- Keep every **bold** span word for word, in the same order. Bold spans are field labels, such as **Epic**, **Stake 4.**, **Given**, **If not** or **We ship.**
- Keep every ID exactly as written, such as "Epic 32", "Item 91", "A65", "case 7.3" or "1.V2".
- Keep every *italic* span word for word. It quotes the name of an epic, item or assumption, or names a part of a document.
- Keep every number, score, date, percentage, unit name and system name.
- Keep these terms exactly: OPSCAP, SYSCAP, FMC, PMC, NMC, Standby, reportable, reporter, watch officer, subscriber, published dataset, draft, unit page, job aid, Warp Core, Warp Core Secret, NIPR, SIPR, Maven, Foundry, Palantir, NOFORN, low-code, Action, Function, layout group, squadron type, probe, delivery, upkeep, discovery, spike, epic, item, assumption, validation case, test case, baseline, timing standard, product owner, platform owners, CFC, CSpOC, NSDC, HQ, S9LA, Rise8, and unit names such as 2 NWS.
- Don't add facts, examples, targets or reasons. Keep every condition, exception and qualifier, such as "only", "unless", "until", "at most", "exactly one" and "never", because these carry the rules. Keep hedges just as uncertain.
- Use only bold, italic, `code` and flat lists. No tables, links, HTML, checkboxes or nested lists.

In notes, list up to five changes you weren't sure kept the meaning, each with the original wording. Leave notes empty if there are none."""

OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "blocks": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"id": {"type": "string"}, "text": {"type": "string"}},
                "required": ["id", "text"],
                "additionalProperties": False,
            },
        },
        "notes": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["blocks", "notes"],
    "additionalProperties": False,
}


# --- Parsing -----------------------------------------------------------------

class Block:
    def __init__(self, lines, kind, section):
        self.lines = lines
        self.kind = kind          # blank, heading, rule, fence, table, testcase, prose
        self.section = section    # index of the block holding the governing # or ## heading

    @property
    def text(self):
        return "\n".join(self.lines)

    @property
    def hash(self):
        return block_hash(self.text)


def block_hash(text):
    normalised = "\n".join(line.rstrip() for line in text.split("\n"))
    return hashlib.sha256(normalised.encode("utf-8")).hexdigest()[:16]


def text_kind(lines):
    if re.match(r"^\*\*\d+\.\d+ · ", lines[0]):
        return "testcase"
    if any(line.lstrip().startswith("|") for line in lines):
        return "table"
    return "prose"


def parse(text):
    """Split text into blocks whose texts, joined by newlines, give back the text."""
    lines = text.split("\n")
    blocks, section, i = [], None, 0
    while i < len(lines):
        line = lines[i]
        if line.strip() == "":
            j = i
            while j < len(lines) and lines[j].strip() == "":
                j += 1
            blocks.append(Block(lines[i:j], "blank", section))
        elif line.lstrip().startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].lstrip().startswith("```"):
                j += 1
            j = min(j + 1, len(lines))
            blocks.append(Block(lines[i:j], "fence", section))
        elif line.startswith("#"):
            if re.match(r"^##? ", line):
                section = len(blocks)
            j = i + 1
            blocks.append(Block(lines[i:j], "heading", section))
        elif line.strip() == "---":
            j = i + 1
            blocks.append(Block(lines[i:j], "rule", section))
        else:
            j = i + 1
            while (j < len(lines) and lines[j].strip() not in ("", "---")
                   and not lines[j].startswith("#") and not lines[j].lstrip().startswith("```")):
                j += 1
            blocks.append(Block(lines[i:j], text_kind(lines[i:j]), section))
        i = j
    return blocks


# --- Checks ------------------------------------------------------------------

def bold_spans(text):
    return re.findall(r"\*\*[^*\n]+?\*\*", text)


def italic_spans(text):
    return set(re.findall(r"(?<!\*)\*[^*\n]+?\*(?!\*)", re.sub(r"\*\*[^*\n]+?\*\*", "", text)))


def ids(text):
    return set(re.findall(r"\b(?:Epic|Item) \d+\b|\bA\d+\b|\b\d+\.V?\d+\b", text))


def numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?%?", text))


def line_marker(line):
    return re.match(r"^\s*(?:[-*+]|\d+\.)?\s*", line).group(0).strip()


def has_word(word, text):
    return re.search(r"\b" + re.escape(word) + r"\b", text, re.IGNORECASE) is not None


def problems(old, new):
    """Return why a rewrite breaks the format rules, or an empty list if it doesn't."""
    found = []
    old_lines, new_lines = old.split("\n"), new.split("\n")
    if len(old_lines) != len(new_lines):
        found.append(f"line count changed from {len(old_lines)} to {len(new_lines)}")
    elif [line_marker(l) for l in old_lines] != [line_marker(l) for l in new_lines]:
        found.append("a bullet or number marker changed")
    if any(l.strip() == "" for l in new_lines):
        found.append("a blank line was added")
    if bold_spans(old) != bold_spans(new):
        found.append("bold labels changed")
    if italic_spans(old) != italic_spans(new):
        found.append(f"italic spans changed: {sorted(italic_spans(old) ^ italic_spans(new))}")
    if ids(old) != ids(new):
        found.append(f"IDs changed: {sorted(ids(old) ^ ids(new))}")
    if numbers(old) != numbers(new):
        found.append(f"numbers changed: {sorted(numbers(old) ^ numbers(new))}")
    lost = [t for t in PROTECTED_TERMS if t in old and t not in new]
    if lost:
        found.append(f"terms dropped: {lost}")
    lost = [q for q in QUALIFIERS if has_word(q, old) and not has_word(q, new)]
    if lost:
        found.append(f"qualifiers dropped: {lost}")
    if re.search(r"\]\(|<[a-zA-Z/]|^\s*\||^\s*- \[|^\s+[-*+] ", new, re.MULTILINE) and not re.search(
            r"\]\(|<[a-zA-Z/]|^\s*\||^\s*- \[|^\s+[-*+] ", old, re.MULTILINE):
        found.append("added a link, HTML, table, checkbox or nested list")
    return found


# --- Calling Claude ----------------------------------------------------------

def section_text(blocks, start):
    """The text from a # or ## heading to the next one, for context."""
    if start is None:
        start = 0
    end = start + 1
    while end < len(blocks) and not (blocks[end].kind == "heading"
                                      and re.match(r"^##? ", blocks[end].lines[0])):
        end += 1
    return "\n".join(b.text for b in blocks[start:end])


def simplify_section(ask, context, targets):
    """Send one section's changed blocks to Claude. Returns ({id: text}, notes)."""
    listed = "\n\n".join(f'<block id="{bid}">\n{text}\n</block>' for bid, text in targets.items())
    prompt = (f"<section>\n{context}\n</section>\n\n"
              f"Rewrite these blocks from the section:\n\n{listed}")
    data = ask(prompt)
    return {b["id"]: b["text"].strip("\n") for b in data["blocks"]}, data["notes"]


def find_claude_cli():
    """The Claude Code CLI: CLAUDE_CLI, then claude on PATH, then the newest copy an editor extension carries."""
    if os.environ.get("CLAUDE_CLI"):
        return os.environ["CLAUDE_CLI"]
    on_path = shutil.which("claude")
    if on_path:
        return on_path
    home = Path.home()
    found = []
    for editor in (".vscode", ".vscode-insiders", ".cursor", ".antigravity-ide", ".windsurf"):
        found += (home / editor / "extensions").glob("anthropic.claude-code-*/resources/native-binary/claude*")
    if found:
        return str(max(found, key=lambda p: p.stat().st_mtime))
    sys.exit("Can't find the Claude Code CLI. Install Claude Code and sign in with your claude.ai "
             "account, or set CLAUDE_CLI in .env to the path of the claude program.")


def ask_with_claude_ai():
    """Ask through Claude Code in headless mode, signed in with your claude.ai account."""
    cli = find_claude_cli()
    workdir = tempfile.mkdtemp(prefix="simplify-")  # so no project's CLAUDE.md or settings load

    def ask(prompt):
        result = subprocess.run(
            [cli, "-p", "--model", MODEL, "--effort", "medium", "--system-prompt", SYSTEM_PROMPT,
             "--tools", "", "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence",
             "--output-format", "json", "--json-schema", json.dumps(OUTPUT_SCHEMA)],
            input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=workdir,
        )
        try:
            reply = json.loads(result.stdout)
        except json.JSONDecodeError:
            raise RuntimeError(f"Claude Code failed: {(result.stderr or result.stdout).strip()[:300]}")
        if reply.get("is_error") or "structured_output" not in reply:
            raise RuntimeError(f"Claude Code failed: {str(reply.get('result'))[:300]}")
        return reply["structured_output"]

    return ask


def ask_with_api():
    """Ask through the Anthropic API, with the key in ANTHROPIC_API_KEY."""
    import anthropic
    client = anthropic.Anthropic()

    def ask(prompt):
        with client.beta.messages.stream(
            model=MODEL,
            max_tokens=64000,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
            output_config={"effort": "medium", "format": {"type": "json_schema", "schema": OUTPUT_SCHEMA}},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        ) as stream:
            response = stream.get_final_message()
        if response.stop_reason == "refusal":
            raise RuntimeError("Claude declined to rewrite this section")
        if response.stop_reason == "max_tokens":
            raise RuntimeError("the reply was cut off at the token limit")
        return json.loads(next(b.text for b in response.content if b.type == "text"))

    return ask


# --- Main --------------------------------------------------------------------

def load_state():
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {}


def save_state(state):
    STATE_FILE.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def read_doc(path):
    raw = path.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    return raw.replace("\r\n", "\n"), newline


def write_doc(path, text, newline):
    path.write_bytes(text.replace("\n", newline).encode("utf-8"))


def heading_of(blocks, block):
    return blocks[block.section].lines[0] if block.section is not None else "(top of file)"


def run_file(name, args, state, ask):
    path = ROOT / name
    text, newline = read_doc(path)
    blocks = parse(text)
    assert "\n".join(b.text for b in blocks) == text, f"{name}: parsing lost text"

    if args.init:
        state[name] = sorted({b.hash for b in blocks if b.kind != "blank"})
        print(f"{name}: marked {len(state[name])} blocks as done")
        return
    if name not in state and not args.all:
        print(f"{name}: no record of what is done yet. Run with --init to mark today's text "
              f"as done, or --all to simplify every block.")
        return

    done = set(state.get(name, []))
    changed = [i for i, b in enumerate(blocks)
               if b.kind == "prose" and (args.all or b.hash not in done)
               and heading_of(blocks, b).strip() not in KEEP_SECTIONS]
    if not changed:
        print(f"{name}: nothing changed")
    by_section = {}
    for i in changed:
        by_section.setdefault(blocks[i].section, []).append(i)

    if args.dry_run:
        for section, indexes in by_section.items():
            print(f"{name}: {heading_of(blocks, blocks[indexes[0]])} — {len(indexes)} block(s)")
            for i in indexes:
                print(f"    {blocks[i].lines[0][:100]}")
        return

    failed = set()

    def work(section, indexes):
        targets = {f"B{i}": blocks[i].text for i in indexes}
        return section, indexes, simplify_section(ask, section_text(blocks, section), targets)

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        futures = [pool.submit(work, s, ix) for s, ix in by_section.items()]
        for future in concurrent.futures.as_completed(futures):
            try:
                section, indexes, (rewritten, notes) = future.result()
            except Exception as error:  # report and leave the section's blocks for the next run
                print(f"{name}: a section failed and was left unchanged: {error}")
                continue
            title = heading_of(blocks, blocks[indexes[0]])
            for i in indexes:
                new = rewritten.get(f"B{i}")
                found = ["Claude didn't return this block"] if new is None else problems(blocks[i].text, new)
                if found:
                    failed.add(i)
                    print(f"{name}: {title}: kept the original of “{blocks[i].lines[0][:60]}…” "
                          f"because {'; '.join(found)}")
                    continue
                if new != blocks[i].text:
                    blocks[i].lines = new.split("\n")
                    print(f"{name}: {title}: simplified “{blocks[i].lines[0][:60]}…”")
            for note in notes:
                print(f"{name}: {title}: check: {note}")

    write_doc(path, "\n".join(b.text for b in blocks), newline)
    state[name] = sorted({b.hash for i, b in enumerate(blocks) if b.kind != "blank" and i not in failed})


def load_env():
    """Read KEY=value lines from .env at the repo root, without overriding the environment."""
    path = ROOT / ".env"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            value = value.strip().strip("\"'")
            if value:  # an empty key would hide any other credentials
                os.environ.setdefault(key.strip(), value)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("files", nargs="*", default=DEFAULT_FILES, help="documents, relative to the repo root")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--init", action="store_true", help="mark the current text as done, without calling Claude")
    mode.add_argument("--dry-run", action="store_true", help="list the blocks that would be sent, without calling Claude")
    mode.add_argument("--all", action="store_true", help="simplify every block, not only the changed ones")
    parser.add_argument("--api", action="store_true",
                        help="use the Anthropic API and ANTHROPIC_API_KEY instead of your claude.ai account")
    args = parser.parse_args()

    ask = None
    if not (args.init or args.dry_run):
        load_env()
        ask = ask_with_api() if args.api else ask_with_claude_ai()

    state = load_state()
    for name in args.files:
        run_file(name, args, state, ask)
    if not args.dry_run:
        save_state(state)


if __name__ == "__main__":
    sys.exit(main())
