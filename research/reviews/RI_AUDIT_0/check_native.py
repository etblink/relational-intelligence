"""Bind combined native job archive to L-equivalent source files at Q and log export."""
import hashlib, os, re, sys, zipfile
from pathlib import Path
archive,root=map(Path,sys.argv[1:3])
def check(ok):
    if not ok:
        raise ValueError('evidence mismatch')
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
check(sha(archive)=='36009f3c986352454b4aac149bbd829bf0f0bee09f241cff2d17e8b39cdfb661')
print('archive',sha(archive))
with zipfile.ZipFile(archive) as z:
    check(z.testzip() is None and len(set(z.namelist()))==len(z.namelist())==18)
    read=lambda p:z.read(p).decode('utf8')
    tool=read('toolchain-sha256.txt').split()[0]
    check(tool in (root/'.github/workflows/ri-native-m1a.yml').read_text())
    print('workflow archive pin',tool)
    names=[]
    sources=set()
    for key,sub,count in zip('ABCD',('','m1b/','m1c/','m1d/'),(10,15,18,18)):
        log=read(sub+'verification.log')
        check('RI_HEAD=a4b356b975fd9b3498fafc6ea4a2b6c69143a063' in log)
        check('M1'+key+'_CHECKS_PASSED' in log)
        check('version 4.32.2,' in read(sub+'lean-version.txt'))
        for row in read(sub+'source-sha256.txt').splitlines():
            h,p=row.split()
            f=os.path.normpath('research/'+p.split('/research/')[1])
            check(sha(root/f)==h)
            sources.add(f)
        contract=read(sub+'contract.log')
        records=re.findall(r"'(RI\.M1[A-D]Contract\.\w+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",contract)
        check(len(records)==count and all(x.startswith('RI.M1'+key+'Contract.') for x,_ in records))
        names.extend(x+'\t'+(ax or 'none') for x,ax in records)
        print(key,len(records))
    expected=Path(__file__).with_name('axioms.tsv').read_text().splitlines()[1:]
    check(sorted(names)==sorted(expected) and len(set(names))==61)
    roots=[x for p in (root/'research').glob('native*/*Contract.lean')
           for x in re.findall(r'^#print axioms (\S+)',p.read_text(),re.M)]
    check(sorted(roots)==sorted(x.split('\t')[0] for x in names))
    check(all(set(ax.split(', '))<={'propext','Classical.choice','Quot.sound','none'}
              for ax in (x.split('\t')[1] for x in names)))
    print('unique hash-matched paths',len(sources))
    check(len(sources)==12)
