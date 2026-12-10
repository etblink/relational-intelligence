# HOST-0 — verified worker filesystem inputs

2026-12-10 Pacific. L1-FREEZE / [#32](https://github.com/etblink/relational-intelligence/issues/32). **INPUTS VERIFIED / WORKER ROOTFS PREPARATION OPEN / HOST-0 INCOMPLETE / FZ-PRECHECK BLOCKED.** Baseline [8204533](https://github.com/etblink/relational-intelligence/commit/820453318b30419ab12618b7939529425bea3471). The [local guest](LOCAL_GUEST_INTAKE.md) remains the candidate host.

## Pinned inputs

The exact files in [Ubuntu base provenance](registry/manifest.json) bind the compressed Linux amd64 layer and its uncompressed OCI diff ID. Both hashes were verified before reading the base's package status. The [worker package lock](worker-packages.lock.json) records those hashes, the base status digest, archive signing key fingerprint, three authenticated index digests, package names and exact versions, archive paths, byte counts and package SHA-256 hashes.

An isolated APT 3.0.3 simulation used the read-only dpkg status from the verified layer, the captured `noble`, `noble-updates` and `noble-security` indexes, and no recommended packages. The first pass selected 20 additions for `python3` and `iproute2`. A separate upgrade preview found 12 updates available for installed base packages in the signed security pocket, including libc and its loader. The combined preview selected the same 20 additions, all 12 exact security-pocket updates and zero removals. Each InRelease signature matched the independently established Ubuntu archive key. Each index and all 32 retrieved package bodies matched the corresponding authenticated hashes and sizes. [Ubuntu archive verification](https://documentation.ubuntu.com/security/software-integrity/archive-verification/), [published key fingerprint](https://lists.ubuntu.com/archives/foundations-bugs/2020-June/423313.html).

## Byte evidence

| Candidate runtime file | SHA-256 from package payload |
| --- | --- |
| `/usr/bin/python3.12` | `6aadb2fdb67d93edade833a074619e6be6b060d25ef47b0cebb6f0aa952bd410` |
| `/bin/ip` | `ea200fcc3a7bf723a8e0e2a21ceb3805324812fef36f6ba0552362a9a9e65f92` |
| `/usr/lib/x86_64-linux-gnu/ld-linux-x86-64.so.2` | `bc3a160bc03c5b3d03f8eefada00cc99cb9dee5b0c1057565551b667e087df64` |

The lock records the direct ELF dependencies and the declared symlinks. For example, the base's `/sbin` points to `usr/sbin`, and the iproute2 package's `/sbin/ip` links to `/bin/ip`. Check the actual resolved `/usr/sbin/ip` bytes on the prepared rootfs. The table measures payload files directly. The assembled filesystem, its loader resolution and complete Python runtime inventory require a separate readback after configuration.

The verified input archive has **47 members**, **50,764,998 bytes**, and SHA-256 `a5443ba72d275e07b5e7b3c2f6dcb8c45694680a13f15daf8962d4a9952e425a`. It contains the raw signed indexes and release files, the exact base registry documents and layer, the 32 package bodies, the package lock, the two APT previews and a SHA-256 manifest. The archive was read back locally and every member matched the manifest. Use the independent Ubuntu archive key fingerprint and the pinned OCI digest chain as trust anchors. Treat the preserved indexes as one captured set, with their individual Release dates recorded in the lock.

## Remaining preparation

See [offline replay and assembly review](WORKER_ASSEMBLY.md) for the source checks, staging boundary and filesystem inventory.

Review the exact offline installation and containment boundary before materializing on the guest. Twenty-seven of the 32 packages declare maintainer scripts or triggers. Configuration therefore needs its own reviewed setup step. A raw overlay of package data does not establish equivalent package state or filesystem bytes. Materialize only in an owned staging root, verify complete package configuration, hash the resulting runtime-file tree, and bind the reported interpreter, loader, inspection binary and inputs to that tree. Set up the read-only worker root and the separately pinned worker source only after these checks.

No package was installed or configured, and no package or worker program was executed in assembling these inputs. HOST-1 remains undispatched. [Supervisor source checks](OCI_RUNTIME_CANDIDATE.md#source-only-receipt-binding).
