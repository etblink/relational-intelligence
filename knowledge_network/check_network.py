#!/usr/bin/env python3
"""Read-only checks on the research record. Standard library and Git only.

  python3 -I knowledge_network/check_network.py                      links, anchors and pinned evidence
  python3 -I knowledge_network/check_network.py --dependents PATH    records that link to PATH, with their dates
  python3 -I knowledge_network/check_network.py --unmerged           remote branches whose work is not in this checkout

--unmerged needs every branch: git fetch origin '+refs/heads/*:refs/remotes/origin/*'
A link shows that one record cites another. It does not show logical dependence.
"""
import collections, os, re, subprocess, sys
from urllib.parse import unquote

REPO = "https://github.com/etblink/relational-intelligence"
LINK = re.compile(r"\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)")
PIN = re.compile(re.escape(REPO) + r"/(blob|tree|commit|raw)/([0-9a-f]{7,40})(?:/([^)\s>#\"\]]*))?")


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True)


def prose(path):
    with open(path, encoding="utf-8") as handle:
        return re.sub(r"^(```|~~~).*?^\1", "", handle.read(), flags=re.S | re.M)


def anchors(path):
    seen, found = collections.Counter(), set()
    for title in re.findall(r"^#{1,6}\s+(.*?)\s*#*\s*$", prose(path), flags=re.M):
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title).lower()
        slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
        found.add(slug if not seen[slug] else f"{slug}-{seen[slug]}")
        seen[slug] += 1
    return found | set(re.findall(r'(?:id|name)="([^"]+)"', prose(path)))


def load():
    files = [f for f in git("ls-files", "-co", "--exclude-standard").stdout.splitlines() if os.path.exists(f)]
    folders = {""}
    for name in files:
        while name := os.path.dirname(name):
            folders.add(name)
    return set(files), folders, sorted(f for f in files if f.endswith(".md"))


def targets(path):
    """Yield (raw link, repository path, anchor) for each link into this repository."""
    for raw in LINK.findall(prose(path)):
        pin = re.match(re.escape(REPO) + r"/(?:blob|tree)/[^/]+/([^#]*)", raw)
        if pin:
            yield raw, unquote(pin[1]).rstrip("/"), None
        elif not re.match(r"[a-z]+:", raw):
            name, _, anchor = raw.partition("#")
            full = os.path.normpath(os.path.join(os.path.dirname(path), unquote(name))) if name else path
            yield raw, "" if full == "." else full, anchor


def check():
    files, folders, notes = load()
    broken, count = [], 0
    for note in notes:
        for raw, full, anchor in targets(note):
            if anchor is None:
                continue
            if "/" not in raw and "." not in raw and "#" not in raw and full not in files | folders:
                continue  # mathematics such as [f](u,w), not a link
            count += 1
            if full not in files and full not in folders:
                broken.append(f"missing file    {note}: {raw}")
            elif anchor and full.endswith(".md") and anchor not in anchors(full):
                broken.append(f"missing heading {note}: {raw}")
    inside = set(git("rev-list", "HEAD").stdout.split())
    pins, outside = 0, collections.defaultdict(set)
    for note in notes:
        for _, ref, path in set(PIN.findall(prose(note))):
            if "<" in path:
                continue  # a template, not a citation
            pins += 1
            commit = git("rev-parse", "-q", "--verify", ref + "^{commit}").stdout.strip()
            if not commit:
                broken.append(f"unknown commit  {note}: {ref} (fetch all branches, then recheck)")
            elif path and git("cat-file", "-e", f"{commit}:{unquote(path).rstrip('/.')}").returncode:
                broken.append(f"missing at pin  {note}: {ref[:9]} {path}")
            elif commit not in inside:
                outside[commit].add(note)
    print(f"{len(notes)} notes, {count} local links, {pins} pinned links to this repository, {len(broken)} broken")
    print("\n".join(broken)) if broken else None
    for commit, users in sorted(outside.items()):
        print(f"only on another branch: {commit[:9]}, cited by {', '.join(sorted(users))}")
    return bool(broken)


def dependents(path):
    files, _, notes = load()
    path = os.path.normpath(path)
    if path not in files:
        sys.exit(f"not a tracked file: {path}")
    folder = os.path.dirname(path) if os.path.basename(path) == "README.md" else None

    def cites(note):  # for a study README, any file directly in its folder counts
        return any(full == path or folder and (full == folder or os.path.dirname(full) == folder)
                   for _, full, _ in targets(note))

    rows = [(git("log", "--diff-filter=A", "--format=%cs", "--", n).stdout.split()[-1:] or ["new"], n)
            for n in notes if n != path and os.path.dirname(n) != folder and cites(n)]
    print(f"{len(rows)} notes link to {folder or path}. Citation is not dependence.")
    for date, note in sorted(rows):
        print("created", date[0], note)


def unmerged():
    refs = git("for-each-ref", "--sort=committerdate", "--format=%(refname:short)", "refs/remotes/origin").stdout.split()
    for ref in refs:
        ahead = git("rev-list", "--count", f"HEAD..{ref}").stdout.strip()
        if ref not in ("origin", "origin/HEAD") and ahead != "0":
            changed = git("diff", "--name-only", f"HEAD...{ref}").stdout.split()
            indexed = "index edited" if "knowledge_network/INDEX.md" in changed else "not indexed"
            print(git("log", "-1", "--format=%cs %H", ref).stdout.strip(), f"{ahead:>4} commits, {indexed:<12}", ref)


if __name__ == "__main__":
    os.chdir(git("rev-parse", "--show-toplevel").stdout.strip())
    if sys.argv[1:2] == ["--dependents"] and len(sys.argv) == 3:
        dependents(sys.argv[2])
    elif sys.argv[1:] == ["--unmerged"]:
        unmerged()
    elif not sys.argv[1:]:
        sys.exit(check())
    else:
        sys.exit(__doc__)
