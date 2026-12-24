"""Replay RI snapshot navigation from cached public files or read-only GitHub.
Python 3.12, standard library and Git. No inference. Run in a new disposable directory.
"""
import hashlib, itertools, json, posixpath, re, subprocess
from pathlib import Path
from urllib.parse import urlsplit, unquote
from urllib.request import urlopen

if not __debug__:
    raise SystemExit("Assertions required")
config = json.loads(Path("conf.json").read_text())
heads = {int(n): rev for n, rev in config["heads"].items()}
targets = config["targets"]
ix = "knowledge_network/INDEX.md"
repo = "etblink/relational-intelligence"
base = "https://github.com/" + repo
trees, catalog, counts, delta = {}, {}, {}, {}
ns = [n for n in heads if n]


def path(n, p):
    return Path("snap") / str(n) / p


def read(n, p):
    f = path(n, p)
    if not f.exists():
        f.parent.mkdir(exist_ok=True, parents=True)
        with urlopen(f"https://raw.githubusercontent.com/{repo}/{heads[n]}/{p}",timeout=50) as r:
            f.write_bytes(r.read())
    data = f.read_bytes()
    blob = hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
    assert (blob,len(data)) == trees[n][p], p
    return data.decode("utf8")


def links(line):
    for label, href in re.findall(r"\[([^\]]+)\]\(([^)\s]+)\)",line):
        u = urlsplit(href)
        if u.scheme or u.netloc or not u.path:
            continue
        p = unquote(u.path)
        yield label, posixpath.normpath(posixpath.join("knowledge_network",p)) if not p.startswith("/") else p[1:]


for n, h in heads.items():
    f = path(n, "tree.json")
    if not f.exists():
        f.parent.mkdir(exist_ok=True,parents=True)
        with urlopen(f"https://api.github.com/repos/{repo}/git/trees/{h}?recursive=1",timeout=60) as r:
            tree = json.load(r)
        assert not tree["truncated"]
        f.write_text(json.dumps([(x["path"], x["sha"],x.get("size")) for x in tree["tree"]]))
    trees[n] = {p:(s,b) for p,s,b in json.loads(f.read_text())}
    catalog[n] = read(n,ix)
    paths = set(p for _,p in links(catalog[n]))
    new = [l for l in catalog[n].splitlines() if l and l not in catalog[0].splitlines()]
    delta[n] = [(l.split("]")[0].strip("["),label,p) for l in new for label,p in links(l)]
    counts[n] = dict(files=sum(b is not None for _,b in trees[n].values()),
        markdown=sum(p.endswith(".md") for p in trees[n]), index_bytes=trees[n][ix][1],
        local_targets=len(paths),missing=sorted(paths-set(trees[n])),
        primary_links=[key for key,(k,p) in targets.items() if p in paths and p in trees[n]],
        new_rows=len(new), required_bytes=sum(trees[n][p][1] for p in config["required"]))

# The reader exercise also consumes files outside the added index links.
# Fetch and verify them even in a completely empty working directory.
for source, files in [
    (0, ["AGENTS.md", "research/OPEN_QUESTIONS.md"]),
    (166, ["research/formal/RI_LEAN_07_Integral.lean",
           "research/formal/RI_LEAN_07_Application.lean"]),
]:
    for filename in files:
        read(source, filename)

# Generate the link list without using the named benchmark paths.
routes = []
for n in ns:
    for topic,label,p in delta[n]:
        if p in trees[n] and p not in trees[0] and p.endswith(".md"):
            read(n,p)
            routes.append((n,heads[n],p,trees[n][p][0],topic,label))
def render(rows):
    lines=["# RI · Open research on 20 December 2026", "",
           f"[Reviewed branch snapshot]({base}/tree/{heads[0]}) · [Gate tracker]({base}/issues/28)",
           "", "These links point to four open proposals at the time of the audit. Check current PR state before making decisions. Each file is pinned to a commit. Follow project instructions for any repository work.", ""]
    for n in ns:
        lines += [f"## [PR #{n}]({base}/pull/{n})",""]
        for k,h,p,s,t,l in rows:
            if k==n:
                lines.append(f"- [{t if t==l else t+' · '+l}]({base}/blob/{h}/{p})")
        lines.append("")
    return "\n".join(lines)
nav = render(routes)
Path("RI-open-research.md").write_text(nav)
merge = {}
for a,b in itertools.combinations(ns,2):
    proc=subprocess.run(["git","merge-file","-p",path(a,ix),path(0,ix),path(b,ix)],capture_output=True)
    assert 0 <= proc.returncode < 128
    merge[f"{a}+{b}"]=proc.returncode
# A route is usable only with the pinned path, evidence bytes and expected head.
def assess(rows,missing=()):
    out=set()
    for n,h,p,s,*_ in rows:
        if (n,p) in missing or h!=heads.get(n) or trees[n].get(p,(None,))[0]!=s:
            continue
        for key,(k,pp) in targets.items():
            if (k,pp)==(n,p):
                out.add(key)
    return out
allkeys=set(targets)
assert assess(routes)==allkeys
# Separate discovery route using the pinned Git tree and the exact supplied path.
fallback=[(n,heads[n],p,trees[n][p][0]) for n,p in targets.values()]
for n,p in targets.values():
    read(n,p)
withdraw={}
for n in ns:
    without=[r for r in routes if r[0]!=n]
    substituted=[(k,heads[0] if k==n else h,p,s) for k,h,p,s,*_ in routes]
    lost=allkeys-assess(without)
    assert lost==allkeys-assess(substituted)
    assert assess(without+fallback)==allkeys
    assert assess(without+[r for r in routes if r[0]==n])==allkeys
    withdraw[n]=dict(missing_after_removal_or_wrong_revision=sorted(lost), restored=len(assess(without+fallback)))
for key,(n,p) in targets.items():
    assert allkeys-assess(routes+fallback,[(n,p)])=={key}
    assert assess(routes+fallback)==allkeys
    assert key not in assess([(n,heads[n],p,"bad")])
    assert key not in assess([(n,heads[n],p+".old",trees[n][p][0])])
out=dict(catalogs=counts,pairwise_conflicts=merge, map_bytes=len(nav.encode()),map_links=len(routes),
     aggregate_index_bytes=sum(counts[n]['index_bytes'] for n in ns), withdrawal=withdraw,
     unique_files_in_four_branch_minimum=sum(b for s,b in {trees[n][p] for n in ns for p in config['required']}),
     targets={name:dict(pr=n,path=p,blob=trees[n][p][0],bytes=trees[n][p][1]) for name,(n,p) in targets.items()})
Path("navigation.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps({k:v for k,v in out.items() if k!='targets'},indent=2))
