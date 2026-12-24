"""Bounded relative Markdown link discovery. No writes to upstream sources."""
import collections,csv,hashlib,posixpath,re,sys,urllib.parse
from pathlib import Path
inventory=Path(__file__).with_name('trees.tsv')
with inventory.open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
for label,arg in zip('MQ',sys.argv[1:]):
    paths={row['path']:(row['git_blob'],Path(arg)/row['path']) for row in rows if row['snapshot']=='M'}
    if label=='Q':
        paths.update({row['path']:(row['git_blob'],Path(arg)/row['path']) for row in rows if row['snapshot']=='Q'})
    md={p for p in paths if p.endswith('.md')}
    dirs={parent.as_posix() for p in paths for parent in Path(p).parents}
    adj=collections.defaultdict(set)
    missing=set()
    for p in sorted(md):
        sha,file=paths[p]
        if not file.is_file() and label=='Q':
            file=Path(sys.argv[1])/p
        raw=file.read_bytes()
        if hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()!=sha:
            raise ValueError(p)
        for url in re.findall(r'\]\(([^\s)]+)\)',raw.decode('utf8')):
            u=urllib.parse.urlsplit(url.lstrip("<"))
            if u.scheme or u.netloc or not u.path or u.path.startswith('/'):
                continue
            dest=posixpath.normpath(posixpath.join(posixpath.dirname(p),urllib.parse.unquote(u.path)))
            if dest in paths:
                adj[p].add(dest)
            elif dest not in dirs:
                missing.add((p,dest))
    origin='knowledge_network/INDEX.md'
    seen={origin:0}
    q=collections.deque([origin])
    while q:
        p=q.popleft()
        for dest in adj[p]:
            if dest not in seen:
                seen[dest]=seen[p]+1
                q.append(dest)
    print(label,'Markdown',len(md),'relative edges',sum(map(len,adj.values())),
          'missing',len(missing),'reachable Markdown',len(md&seen.keys()))
    for edge in sorted(missing):
        print('inspect',*edge)
    print('unreached',*sorted(md-seen.keys()))
    for p in sorted(md):
        if ('RSR_30_REL' in p or 'JOINT_DISPOSITION' in p or 'native_' in p
                or 'QSD_TRANSFER' in p or p.endswith('M1D_R1_RECEIPT.md')
                or 'L1_BUILD_BOUNDARY' in p or 'L1_FREEZE_PRECHECK' in p):
            print(seen.get(p,'-'),p)
