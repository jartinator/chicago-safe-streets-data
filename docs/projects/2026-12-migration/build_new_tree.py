"""Turn a checkout of the old repo's main into the tree for jartinator/on-your-left.

Plan: docs/projects/2026-12-repo-review-and-migration.md, step B1 (review) and B4 (push).
Run it on a throwaway checkout; it edits files in place and never touches git.

    python -I build_new_tree.py <tree_dir> --old-sha <full sha of old main> [--tracker N]

--tracker N: the new number of tracker issue #33 after `gh issue transfer` (step B5).
Without it, "#33" stays and the script prints a reminder.

Rerun it on the latest main right before the push, so nothing merged in between is lost.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

OLD = "jartinator/chicago-safe-streets-data"
NEW = "jartinator/on-your-left"
OLD_PAGES = "jartinator.github.io/chicago-safe-streets-data"
NEW_PAGES = "jartinator.github.io/on-your-left"
HERE = Path(__file__).resolve().parent

# Paths that go to the private notes repo or stay behind (§4 of the plan).
REMOVE = [
    "data/smart_streets_violations.csv",   # per-ticket rows for individuals; lawyer question
    ".claude/hooks",                       # retired session guard
    ".claude/launch.json",                 # maintainer's in-app preview config
    "docs/research",
    "docs/screenshots",
    "docs/superpowers/cost-savings-orchestration.md",
]
PUBLIC_OUTBOX_STATUS = {"sent", "answered", "closed"}  # filed FOIA letters are public record

TEXT_EXT = {".md", ".py", ".js", ".html", ".yml", ".yaml", ".txt", ".xml", ".toml", ".cfg", ".json"}
SKIP_DIRS = ("site/api/", ".git/")      # emit_api.py regenerates site/api, except the hand-written schemas/

GITIGNORE_ADD = """
# Added at the move to jartinator/on-your-left (2026-12).
.superpowers/
.pytest_cache/
.claude/settings.local.json
.claude/worktrees/
# Per-ticket Smart Streets rows: kept off the public repo. See DECISIONS.md.
data/smart_streets_violations.csv
"""


def outbox_removals(root):
    out = []
    for f in sorted((root / "docs/outbox").glob("20*.md")):
        status = re.search(r"^status:\s*(\S+)", f.read_text(encoding="utf-8"), re.M)
        public = "--foia--" in f.name and status and status.group(1) in PUBLIC_OUTBOX_STATUS
        if not public:
            out.append(f.relative_to(root).as_posix())
    return out


def remove(root, rels):
    for rel in rels:
        p = root / rel
        if p.is_dir():
            shutil.rmtree(p)
        elif p.exists():
            p.unlink()
        else:
            print(f"  (already absent) {rel}")


def text_files(root):
    for p in root.rglob("*"):
        rel = p.relative_to(root).as_posix()
        generated = rel.startswith(SKIP_DIRS) and not rel.startswith("site/api/v1/schemas/")
        if p.is_file() and p.suffix in TEXT_EXT and not generated \
                and not rel.endswith(".geojson"):
            yield p, rel


def rewrite(root, removed, sha, tracker):
    permalink = f"https://github.com/{OLD}/blob/{sha}/"
    # Only docs get pinned links. Never link to the ticket file or local config.
    linkable = [r for r in removed if r.startswith("docs/")]
    removed_re = "|".join(re.escape(r) for r in sorted(linkable, key=len, reverse=True))
    # A removed path, bare or inside an old-repo blob/tree URL, becomes a pinned old-repo link.
    path_re = re.compile(
        rf"(?:https://github\.com/{re.escape(OLD)}/(?:blob|tree)/main/|(?:\.\./)+|(?<![\w./]))"
        rf"((?:{removed_re})[\w./§%\-]*)")
    ref_re = re.compile(r"\b(PRs?|[Pp]ull requests?|[Ii]ssues?|[Cc]loses|[Ff]ixes)\s+#(\d{1,3})\b")
    keep_old_re = re.compile(rf"github\.com/{re.escape(OLD)}/(?:issues|pull)/(\d+)")
    changed = 0
    for p, rel in text_files(root):
        s0 = s = p.read_text(encoding="utf-8", errors="surrogateescape")
        s = path_re.sub(lambda m: permalink + m.group(1), s)
        s = ref_re.sub(lambda m: m.group(0) if m.group(2) == "33"
                       else f"{m.group(1)} {OLD}#{m.group(2)}", s)
        # Protect links that must keep pointing at the old repo, then move the rest.
        held = []

        def hold(m):
            held.append(m.group(0))
            return f"\x00{len(held) - 1}\x00"
        s = re.sub(rf"https://github\.com/{re.escape(OLD)}/blob/{sha}/", hold, s)
        s = keep_old_re.sub(lambda m: m.group(0) if (m.group(1) == "33" and tracker)
                            else hold(m), s)
        s = re.sub(rf"{re.escape(OLD)}#\d+", hold, s)
        s = s.replace(OLD_PAGES, NEW_PAGES).replace(f"github.com/{OLD}", f"github.com/{NEW}")
        s = s.replace("chicago-safe-streets-data/1.0", "on-your-left/1.0")
        s = s.replace(f"repo:{OLD}", f"repo:{NEW}").replace(f'"{OLD})"', f'"{NEW})"')
        s = s.replace('/marge claim chicago-safe-streets-data', '/marge claim on-your-left')
        if tracker:
            s = s.replace(f"github.com/{NEW}/issues/33", f"github.com/{NEW}/issues/{tracker}")
            s = re.sub(r"(?<=[Tt]racker issue )#33\b|(?<=[Tt]racker )#33\b|(?<=issue )#33\b|"
                       r"(?<=update )#33\b|(?<=on )#33\b", f"#{tracker}", s)
        s = re.sub(r"\x00(\d+)\x00", lambda m: held[int(m.group(1))], s)
        if s != s0:
            p.write_text(s, encoding="utf-8", errors="surrogateescape", newline="")
            changed += 1
    return changed


def edit(root, rel, old, new):
    p = root / rel
    s = p.read_text(encoding="utf-8")
    if old not in s:
        sys.exit(f"edit failed, text not found in {rel}: {old[:60]!r}")
    p.write_text(s.replace(old, new, 1), encoding="utf-8", newline="")


def append(root, rel, text):
    p = root / rel
    p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + text, encoding="utf-8",
                 newline="")


def structural_edits(root, sha):
    append(root, ".gitignore", GITIGNORE_ADD)
    # Data guard must run on every PR before it can be a required check.
    edit(root, ".github/workflows/data-guard.yml",
         '  pull_request:\n    paths:\n      - "site/data/**"\n      - "site/api/**"\n'
         '      - "pipeline/**"\n      - ".github/workflows/data-guard.yml"\n',
         "  pull_request:\n")
    edit(root, "README.md", "# On Your Left! (OYL)\n",
         "# On Your Left! (OYL)\n\n"
         f"> Moved here from [`{OLD}`](https://github.com/{OLD}) in December 2026 "
         f"with a fresh history. Earlier history, issues and pull requests: "
         f"[the old repo at `{sha[:7]}`](https://github.com/{OLD}/tree/{sha}).\n")
    edit(root, "CONTRIBUTING.md", "## Ground rules for PRs\n\n",
         "## Ground rules for PRs\n\n"
         "- AI tools are welcome. You own every line you submit, whoever wrote it.\n"
         "  Say which tool you used in the PR, and run both test suites first.\n"
         "  Your agent's rules are in `AGENTS.md`.\n")
    edit(root, ".github/PULL_REQUEST_TEMPLATE.md", "## Checklist\n\n",
         "## Checklist\n\n"
         "- [ ] AI tool used, if any (name it): ____ — I reviewed its output and ran both test suites\n")
    form_fields = """  - type: textarea
    id: files
    attributes:
      label: Files likely involved
      description: Paths, if you know them. Helps a person or an AI agent start in the right place.
      placeholder: "pipeline/aggregate.py, site/assets/js/ward.js"
    validations:
      required: false
  - type: textarea
    id: done
    attributes:
      label: Done means
      description: A test that passes, a check that goes green, or what a page should show.
    validations:
      required: false
  - type: input
    id: rules
    attributes:
      label: Data rules that apply
      description: Any rule in AGENTS.md ("Never", "Ask first", caveats) this touches. "Not sure" is fine.
    validations:
      required: false
"""
    edit(root, "data/foia/F146238-072126/README.md",
         "[`data/smart_streets_violations.csv`](../../smart_streets_violations.csv)",
         "`data/smart_streets_violations.csv` (kept off the public repo since the 2026-12 "
         "move; see DECISIONS.md)")
    for form in ("feature_request.yml", "bug_report.yml"):
        append(root, f".github/ISSUE_TEMPLATE/{form}", form_fields)
    decisions = (root / "DECISIONS.md").read_text(encoding="utf-8")
    n = max(int(x) for x in re.findall(r"^(\d+)\. \*\*", decisions, re.M)) + 1
    append(root, "DECISIONS.md", f"""
{n}. **The project moved to `{NEW}` with a fresh history (2026-12).** The old repo,
    `{OLD}`, keeps the full history up to `{sha[:7]}`, plus its issues and pull
    requests. A fresh history leaves out `data/smart_streets_violations.csv`: its
    82,880 per-ticket rows for individuals have no names, but a ticket number, time
    and place may still identify a person. The file stays on the maintainer's disk
    and is now `.gitignore`d. Research notes, unsent outbox drafts and screenshots
    moved to a private notes repo; links to them point at the old repo, pinned to
    `{sha[:7]}`. Plan of record: the migration plan in the notes repo.
""")
    for f in (HERE / "new-files").rglob("*"):
        if f.is_file():
            dst = root / f.relative_to(HERE / "new-files")
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, dst)


def dangling_md_links(root):
    bad = []
    for p, rel in text_files(root):
        if p.suffix != ".md":
            continue
        for m in re.finditer(r"\]\(([^)\s#]+)(?:#[^)]*)?\)", p.read_text(encoding="utf-8")):
            target = m.group(1)
            if re.match(r"[a-z]+:", target):
                continue
            if not (p.parent / target).resolve().exists():
                bad.append(f"{rel} -> {target}")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tree", type=Path)
    ap.add_argument("--old-sha", required=True)
    ap.add_argument("--tracker", type=int)
    a = ap.parse_args()
    root = a.tree.resolve()
    if len(a.old_sha) != 40:
        sys.exit("--old-sha must be the full 40-character sha")
    removed = REMOVE + outbox_removals(root)
    print("Removing:", *removed, sep="\n  ")
    remove(root, removed)
    print(f"Rewrote {rewrite(root, removed, a.old_sha, a.tracker)} files.")
    structural_edits(root, a.old_sha)
    for cmd in (["python", "sync_skill.py"], ["python", "emit_api.py"]):
        subprocess.run(cmd, cwd=root / "pipeline", check=True)
    bad = dangling_md_links(root)
    print(f"Dangling relative links in .md files: {len(bad)}", *bad, sep="\n  ")
    left = subprocess.run(["git", "grep", "-nI", "chicago-safe-streets-data", "--", "."],
                          cwd=root, capture_output=True, text=True).stdout.splitlines()
    print(f"Lines still naming the old repo: {len(left)} (pinned links and history are expected)")
    if not a.tracker:
        print("REMINDER: rerun with --tracker N after `gh issue transfer` (step B5).")


if __name__ == "__main__":
    main()
