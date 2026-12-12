# RI-HOST0 — read-only guest inventory, continuation

Owner relayed three VirtualBox terminal screenshots after P0-R1 startup/evidence checkpoint cb24b8161e620025fe2aaff057cb1eaa3779ca03. **OWNER_RELAYED_OBSERVATION / NOT_INDEPENDENTLY_ATTESTED / PREVIEW_DISABLED.** No guest operation by Project Lead. No sudo, installation, service creation, configuration change or task launch reported in the supplied command transcript.

| Command | Transcribed observation |
|---|---|
| hostname | ri-host0 |
| uname -r | 6.8.0-155-generic |
| systemctl --version | systemd 255 (255.4-1ubuntu8.18); default-hierarchy=unified |
| python3 --version | Python 3.12.3 |
| readlink -f /usr/bin/python3 | /usr/bin/python3.12 |
| sha256sum /usr/bin/python3 | 6aadb2fdb67d93edade833a074619e6be6b060d25ef47b0cebb6f0aa952bd410 |
| cat /sys/fs/cgroup/cgroup.controllers | cpuset cpu io memory hugetlb pids rdma misc |
| cat /sys/fs/cgroup/cgroup.subtree_control | cpuset cpu io memory pids |

Screenshot SHA256 identities (original supplied WebP bytes inspected locally; images not uploaded to repository):
- image(8).webp: d1b9a20bcae139a64bec68dd337ce549e75620452cafb103d6009ae72043ea7e
- image(9).webp: 38c98f62dc05a507c78f7c26cca7ba75237094d9e657deec896aa67d32a36d9d
- image(10).webp: e110c26a5fac47b7326f693a91cf02e1042ba56f97c5d49148b2f16e32c85ba9

CPU, memory and pids are available and enabled at the hierarchy root. This is not evidence of exact delegation to a dedicated prospective preparation service. Other enabled controllers at the root are not themselves a violation of the exact task delegation contract. Python version matches the targeted CI runtime version, not necessarily the same binary or dependency set. The owner-relayed interpreter digest has not yet been independently checked against the Ubuntu package payload; startup dependency closure, boot identity, actual service properties and runtime attestation remain open.

Next read-only intake: installed Python/systemd package versions, existing service's observable delegation property names/values (containerd.service as a reference, not the prospective service), and system.slice controller availability/readback. Missing/unavailable properties are not inferred. No new unit or workload authorized. FZ-PRECHECK remains BLOCKED.
