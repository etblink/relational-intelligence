"""Synthetic HOST-0 regression tests; never invoke Docker, ip, or LAB-0."""
from copy import deepcopy
import importlib.util
from pathlib import Path
import unittest

def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

p=load("probe")
h=load("host")

def topology():
    t={"links":[{"ifname":"lo","ifindex":1,"link_type":"loopback","flags":["LOOPBACK","UP"]}]}
    for f,addr in (("-4","127.0.0.1"),("-6","::1")):
        t[f+"_addr"]=[{"ifname":"lo","addr_info":[{"local":addr}]}]
        t[f+"_route"]=[{"dev":"lo","dst":addr}]
        t[f+"_rule"]=[{"priority":0,"src":"all","table":"local"},{"priority":32766,"src":"all","table":"main"}]
    return t

def status():
    return {"Uid":"65534 65534 65534 65534","Gid":"65534 65534 65534 65534","Groups":"",
        **{k:"0" for k in ("CapInh","CapPrm","CapEff","CapBnd","CapAmb")},
        "NoNewPrivs":"1","Seccomp":"2"}

def config():
    return {"Image":"test-image","NetworkSettings":{"Networks":{"none":{}}},"Mounts":[],
      "Config":{"User":"65534:65534","OpenStdin":False,"Tty":False,"Volumes":None,
                "Healthcheck":{"Test":["NONE"]},"Entrypoint":["/usr/bin/env"],"Cmd":h.ENTRY_ARGS[:],
                "Env":["PATH=/usr/bin:/bin"]},
      "HostConfig":{"NetworkMode":"none","PidMode":"","IpcMode":"none","UTSMode":"","UsernsMode":"",
        "CgroupnsMode":"private","Privileged":False,"CapDrop":["ALL"],"CapAdd":None,
        "SecurityOpt":["no-new-privileges=true"],"GroupAdd":None,"Binds":None,"Devices":[],
        "DeviceRequests":None,"PortBindings":{},"ExtraHosts":None,"ReadonlyRootfs":True,
        "Memory":h.M,"MemorySwap":h.M,"NanoCpus":1000000000,"PidsLimit":16,
        "RestartPolicy":{"Name":"no"},"OomKillDisable":False,"Runtime":"runc",
        "Ulimits":[{"Name":k,"Soft":v,"Hard":v} for k,v in h.ULIMITS.items()]}}

class Synthetic(unittest.TestCase):
    def test_topology(self):
        self.assertTrue(all(p.topology_checks(topology()).values()))
        mutations=[
            lambda t:t["links"].append({"ifname":"sit0"}),
            lambda t:t["links"][0].update(link_type="ether"),
            lambda t:t["links"][0].update(link_index=2),
            lambda t:t["-4_addr"][0]["addr_info"][0].update(local="192.0.2.1"),
            lambda t:t["-4_addr"][0].pop("addr_info"),
            lambda t:t["-4_route"][0].update(dst="default"),
            lambda t:t["-4_route"][0].update(gateway="192.0.2.1"),
            lambda t:t["-4_route"][0].update(nhid=1),
            lambda t:t["-4_rule"].pop(),
            lambda t:t["-6_rule"].append({"priority":1,"src":"all","table":"main"})]
        for mutate in mutations:
            with self.subTest(mutate=mutate):
                t=topology(); mutate(t)
                self.assertFalse(all(p.topology_checks(t).values()))
    def test_credentials(self):
        self.assertTrue(all(p.credentials(status()).values()))
        for k,v in (("Uid","65534 65534 0 65534"),("Gid","65534 65534 65534 0"),
                    ("Groups","1"),("CapEff","1"),("CapBnd","1"),("NoNewPrivs","0"),("Seccomp","0")):
            with self.subTest(k=k):
                s=status(); s[k]=v
                self.assertFalse(all(p.credentials(s).values()))
                self.assertFalse(h.status_matches(s,status()))
        self.assertTrue(h.status_matches(status(),status()))
    def test_config(self):
        def check(i): return h.complete(h.config_checks(i,"test-image",["PATH=/usr/bin:/bin"]),h.CONFIG_KEYS)
        self.assertTrue(check(config()))
        mutations={"NetworkMode":"bridge","Privileged":True,"CapAdd":["NET_ADMIN"],
                   "SecurityOpt":["no-new-privileges=false"],"Memory":0,"PidMode":"host",
                   "ReadonlyRootfs":False,"Binds":["/var/run/docker.sock:/socket"],
                   "Tmpfs":{"/tmp":"rw"},"UsernsMode":"host","CgroupnsMode":"host",
                   "Sysctls":{"net.ipv4.ip_forward":"1"},"Runtime":"custom",
                   "VolumesFrom":["x"],"OomKillDisable":True,"Ulimits":[]}
        for k,v in mutations.items():
            with self.subTest(k=k):
                i=config(); i["HostConfig"][k]=v
                self.assertFalse(check(i))
        for k,v in (("Env",["PATH=/usr/bin:/bin","EXTRA=1"]),("Entrypoint",["/bin/sh"]),
                    ("Healthcheck",{"Test":["CMD","true"]})):
            with self.subTest(k=k):
                i=config(); i["Config"][k]=v
                self.assertFalse(check(i))
        i=config(); i["Image"]="wrong"
        self.assertFalse(check(i))
    def test_receipt_exact_inventory(self):
        self.assertEqual(p.CHECK_KEYS,h.WORKER_KEYS)
        checks={k:True for k in h.WORKER_KEYS}
        before={"checks":checks,"source_sha256":"hash"}
        result={"checks":checks,"stable_observation":True,"after":deepcopy(before)}
        self.assertTrue(h.receipt_ok(before,result,"0","hash"))
        for mutate in (lambda c:c.clear(),lambda c:c.pop("zero_capability_sets"),
                       lambda c:c.update(extra=True),lambda c:c.update(pid_one=None)):
            with self.subTest(mutate=mutate):
                b=deepcopy(before); r=deepcopy(result)
                mutate(b["checks"])
                self.assertFalse(h.receipt_ok(b,r,"0","hash"))
        r=deepcopy(result); r["after"]["checks"]["pid_one"]=False
        self.assertFalse(h.receipt_ok(before,r,"0","hash"))
        self.assertFalse(h.receipt_ok(before,result,"1","hash"))
        self.assertFalse(h.receipt_ok(before,result,"0","wrong"))
        self.assertFalse(h.complete({},h.HOST_KEYS))

if __name__=="__main__":
    unittest.main()
