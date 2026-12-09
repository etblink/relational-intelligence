"""FZ-PRECHECK: standalone, non-inference Linux host feasibility probe.

No lab0 import, authority record, privilege escalation, or experiment.
Run with the intended CPython and operator, using -I -S -B.
Exit 0 means these limited probes passed, not FREEZE or L2 authorization.
"""
import hashlib
import json
import os
from pathlib import Path
import platform
import resource
import signal
import struct
import subprocess
import sys
import tempfile
import time

MEMORY = 512 * 1024 * 1024
FILE_CAP = 512 * 1024 * 1024
CPU = 1800
UNSHARE = Path('/usr/bin/unshare')


def sha(path):
    # hashlib.file_digest was introduced in Python 3.11.
    digest = hashlib.sha256()
    with open(path, 'rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def child_result(args, cwd):
    start = time.monotonic()
    p = subprocess.Popen(args, cwd=cwd, stdin=subprocess.DEVNULL,
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         start_new_session=True, close_fds=True,
                         env={'PATH': '/usr/bin:/bin', 'LC_ALL': 'C', 'TZ': 'UTC'})
    timeout = False
    try:
        out, err = p.communicate(timeout=8)
    except subprocess.TimeoutExpired:
        timeout = True
        os.killpg(p.pid, signal.SIGKILL)
        out, err = p.communicate()
    return {'exit': p.returncode, 'timeout': timeout,
            'stdout': out.decode('utf-8', 'replace')[:4096],
            'stderr': err.decode('utf-8', 'replace')[:4096],
            'elapsed_seconds': round(time.monotonic()-start, 6)}


def probe(destination):
    exe = str(Path(sys.executable).resolve())
    f = sys.float_info
    env = {'python': platform.python_implementation()+' '+platform.python_version(),
           'python_executable_sha256': sha(exe), 'machine': platform.machine(),
           'system': platform.system(), 'release': platform.release(),
           'unshare_sha256': sha(UNSHARE) if UNSHARE.is_file() else None,
           'float': {'radix': f.radix, 'mant_dig': f.mant_dig,
                     'max_exp': f.max_exp, 'min_exp': f.min_exp, 'rounds': f.rounds,
                     'double_format': float.__getformat__('double'),
                     'one_be_hex': struct.pack('>d', 1.).hex()}}
    checks = {'linux_cpython_isolated': sys.platform == 'linux' and
              platform.python_implementation() == 'CPython' and
              bool(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode),
              'binary64': (f.radix, f.mant_dig, f.max_exp, f.min_exp, f.rounds) ==
              (2, 53, 1024, -1021, 1) and env['float']['double_format'].startswith('IEEE')
              and env['float']['one_be_hex'] == '3ff0000000000000'}
    details = {}
    with tempfile.TemporaryDirectory(prefix='ri-precheck-', dir=destination) as scratch:
        base = Path(scratch)
        vfs = os.statvfs(base)
        details['available_bytes'] = vfs.f_bavail*vfs.f_frsize
        # Conservative screening threshold only, not aggregate-cap enforcement.
        checks['disk_screen_4_gib'] = details['available_bytes'] >= 4*1024**3
        fd = os.open(base, os.O_RDONLY | os.O_DIRECTORY)
        try:
            p = base/'sync-test'
            with p.open('xb') as stream:
                stream.write(b'RI non-inference probe\n')
                stream.flush()
                os.fsync(stream.fileno())
            os.fsync(fd)
            checks['exclusive_create_sync_reopen'] = p.read_bytes() == b'RI non-inference probe\n'
        finally:
            os.close(fd)
        limits = ('import resource,json; ' 
                  'pairs=[(resource.RLIMIT_AS,536870912),(resource.RLIMIT_CPU,1800),'
                  '(resource.RLIMIT_FSIZE,536870912),(resource.RLIMIT_CORE,0)]; '
                  '[(resource.setrlimit(k,(v,v))) for k,v in pairs]; '
                  'assert all(resource.getrlimit(k)==(v,v) for k,v in pairs); '
                  'print(json.dumps([resource.getrlimit(k) for k,v in pairs]))')
        details['limits'] = child_result([exe,'-I','-S','-B','-c',limits], base)
        checks['hard_limits_set_readback'] = details['limits']['exit'] == 0
        alarm = ('import signal,time; signal.signal(signal.SIGALRM,signal.SIG_DFL); '
                 'signal.setitimer(signal.ITIMER_REAL,0.1); time.sleep(5)')
        details['alarm'] = child_result([exe,'-I','-S','-B','-c',alarm], base)
        checks['default_alarm_exit'] = details['alarm']['exit'] == -int(signal.SIGALRM)
        net = ('import os,sys,json; from pathlib import Path; '
               'parent=os.getppid(); before=os.readlink(f"/proc/{parent}/ns/net"); '
               'after=os.readlink("/proc/self/ns/net"); '
               'interfaces=[s.split(":",1)[0].strip() for s in Path("/proc/net/dev").read_text().splitlines()[2:] if ":" in s]; '
               'assert before==sys.argv[1] and after!=before and set(interfaces)=={"lo"}; '
               'assert os.getsid(0)==os.getpid()==os.getpgrp(); '
               'print(json.dumps({"namespace_distinct":True,"interfaces":interfaces,"session_leader":True}))')
        if UNSHARE.is_file():
            details['namespace'] = child_result([str(UNSHARE),'--net','--',exe,
                '-I','-S','-B','-c',net,os.readlink('/proc/self/ns/net')], base)
            checks['namespace_isolation'] = details['namespace']['exit'] == 0
        else:
            details['namespace'] = {'error': 'unshare missing'}
            checks['namespace_isolation'] = False
    return {'schema':'ri-freeze-host-probe-v1','scope':'non-inference only',
            'operator_uid':os.getuid(),'environment':env,'checks':checks,'details':details,
            'status':'LIMITED_PROBES_PASS' if all(checks.values()) else 'BLOCKED',
            'not_checked':['target host selection and immutability','full supervisor watchdog and cleanup',
                           'aggregate disk cap','actual runtime inventory','manifest materialization',
                           'LAB-0 execution']}


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('usage: python -I -S -B precheck.py OUTPUT.json (new path)')
    dest = Path(sys.argv[1]).resolve()
    result = probe(dest.parent)
    raw = (json.dumps(result, sort_keys=True, indent=2)+'\n').encode('ascii')
    with dest.open('xb') as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    fd = os.open(dest.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
    print(result['status'])
    raise SystemExit(0 if result['status']=='LIMITED_PROBES_PASS' else 1)
