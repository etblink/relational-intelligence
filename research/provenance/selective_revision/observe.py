"""Extract a compact record from actual positive-pair comparisons."""
from hashlib import sha256
from pathlib import Path
import sys

from policy import SOURCES, PAIRS, ALL

HERE = Path(__file__).resolve().parents[2] / "archive_revision"
for filename,digest in [
    ('archive.json','48ad5d64ad9f2f9ea855aa36873bcd93c4faf4fab95a914aa7847c346f958591'),
    ('prototype.py','d0dfa854eb2fb586df9b08277b7b1aacc8595518d7d453f5dc48c8ab98a2f62a')]:
    if sha256((HERE/filename).read_bytes()).hexdigest()!=digest:
        raise ValueError("Archive changed")
sys.path.insert(0,str(HERE))
import prototype as source


class Token:
    def __init__(self, name, log):
        self.index = SOURCES.index(name)
        self.log = log

    def __ne__(self, other):
        a,b = sorted((self.index,other.index))
        self.log.append((a,b))
        return a!=b


class Logged:
    def __init__(self, reading):
        self.reading = reading
        self.log = []

    def decode(self, row):
        term,owner = self.reading.decode(row)
        return term,Token(owner,self.log)


def inputs(archive,packet):
    now = source.snapshot(archive,packet,'now')
    later = source.snapshot(archive,'....','replace_scan')
    return [(now,name) for name in ('Ring','Lake','Fold')]+[(later,'Ring')]


def observe(archive,packet,reading):
    assert not reading.shared
    cache = calls = 0
    old = ''
    for j,(rows,name) in enumerate(inputs(archive,packet)):
        wrapped = Logged(reading)
        proof = source.evaluate(rows,wrapped,{name:archive['proposals'][name]})[name]
        calls += len(wrapped.log)
        comparisons = sum(1<<PAIRS.index(edge) for edge in set(wrapped.log)
                          if edge[0]!=edge[1])
        assert comparisons <= ALL
        cache |= (comparisons | (int(bool(proof.opposition))<<6)) << (7*j)
        old += proof.status
    assert cache.bit_length()<=28
    return cache,old,calls
