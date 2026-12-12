# HOST-0 — historical runtime package provenance

2026-12-12 Pacific. **ARCHIVE_AUDIT_GREEN / OWNER_RELAYED_INTERPRETER_HASH_CORROBORATED / LIVE_DEPENDENCY_ATTESTATION_OPEN / PREVIEW_DISABLED.** Existing L1-FREEZE only. Source [runtime_archive_audit.py](runtime_archive_audit.py); [guest inventory](LOCAL_GUEST_READONLY_CONTINUATION.md), pinned ed5c12a27c9cd3a098b98f79c73b8545e3912c46. Independently obtained historical archive payloads in GitHub hosted off-guest job, not HOST-1 or an operational preview. Local container DNS resolution for archive.ubuntu.com failed; used branch-only bounded CI. No package installation, extraction to guest, maintainer-script execution, container workload or privilege change.

Exact tested head [18b5d90fbc32cb76bfd280e6f16251c670f34f1d](https://github.com/etblink/relational-intelligence/commit/18b5d90fbc32cb76bfd280e6f16251c670f34f1d), [run 48952556727](https://github.com/etblink/relational-intelligence/actions/runs/48952556727), job 150562979865 success. Historical snapshot https://snapshot.ubuntu.com/ubuntu/20261210T200000Z (chosen near recorded guest package intake; not an assertion of exact original installation archive). Canonical [snapshot documentation](https://ubuntu.com/server/docs/how-to/software/snapshot-service/) and [archive verification](https://documentation.ubuntu.com/security/software-integrity/archive-verification/). Gpgv used runner's installed Ubuntu archive keyring (SHA256 80a36b0a6de2f69f49d2df75ef473ccde121e9e190b9ea01d20a4f63778d5c31), required exact Ubuntu Archive Automatic Signing Key (2018) fingerprint F6ECB3762474EDA9D21B7022871920D1991BC93C. Each of noble, noble-updates, noble-security InRelease signatures and suite/codename checked; signed index SHA256/size matched exact fetched by-hash compressed bytes. Historical authenticity, not freshness/security-update determination.

| Package (amd64) | Version | SHA256 of authenticated archive |
|---|---|---|
| libc6 | 2.39-0ubuntu8.13 | e6fe66bfd5bbb40043020611458689937464965f928832128bb952deb6c4e37f |
| libexpat1 | 2.6.1-2ubuntu0.9 | a0e034d5f62655f7176c888da29ce30578513d8fdfebccad7d0bc3decae224c2 |
| libpython3.12-minimal | 3.12.3-1ubuntu0.18 | d79b8b27a0c92f47658ee72dd5c120063dba237c7d2e54c3748496ec867b17db |
| libpython3.12-stdlib | 3.12.3-1ubuntu0.18 | 25749b7d11d40a3ee0b0acb8d6def294e9cdf5910a11d10ddb9a0114bfeaa1f9 |
| python3.12-minimal | 3.12.3-1ubuntu0.18 | b39f263f2d9e91a82b118b24d3ff16ddd4d1739b9c885972d52ca01185c21d2d |
| systemd | 255.4-1ubuntu8.18 | ba37e7dc1e33690d94a1063543d27f9b17c013a20791c3315b2423fbf9e7ae7b |
| zlib1g | 1:1.3.dfsg-3.1ubuntu2.3 | 376249c8de139568221dbb242318cc8cb8f02299e3a62b7432948e1754fbddf9 |

Authenticated regular interpreter member usr/bin/python3.12 SHA256 **6aadb2fdb67d93edade833a074619e6be6b060d25ef47b0cebb6f0aa952bd410** matched owner screenshot exactly. No other installed file equality claimed, no recursive library or dynamic module inventory; no package archive executed. Actual guest's local dpkg -V is not independent attestation. Archive bodies are reacquirable by pinned snapshot and signed row; artifact contains signed indexes, verification statuses, selected stanzas and log (not the seven deb payloads). Independent artifact download/rehash not performed; provider digest only.

R1 [48952485844](https://github.com/etblink/relational-intelligence/actions/runs/48952485844), head 421fb4a8ace6b24073cbd4b2ab8b905e419fcd2a, job 150562757739, RED: verified noble signature and compressed index digest then stopped at the initial decoder's strict single-stream/trailing bytes check. R2 changes only decompression to validate complete compressed XZ with xz --test, then bounded LZMAFile read (supports multiple streams/padding). Did not relax signatures, exact rows, payload hashes or interpreter equality. No package qualification from R1.

Green artifact 16606614789, sha256:ab646b49b80787f0fe69bf48faee6a94e59410b6f4b192aa900a96d851ed5595, 4575150 bytes, expires 2027-03-12T08:30:08Z. Red artifact 16607745911, sha256:e3ef36ece2e9e9be32c16b04c4cf57ff0f9a5b311de691977957c3692ce31cf2, 1573262 bytes, expires 2027-03-12T08:29:21Z.

Selected decoded R1 log:
```text
2026-12-12T08:29:28.0313674Z HISTORICAL_SNAPSHOT https://snapshot.ubuntu.com/ubuntu/20261210T200000Z
2026-12-12T08:29:28.0318053Z KEYRING_SHA256 80a36b0a6de2f69f49d2df75ef473ccde121e9e190b9ea01d20a4f63778d5c31
2026-12-12T08:29:28.9055768Z BYTES noble.InRelease 255850 cdb2f31d809f589719a53c6ad15f255b27569c4059542ada282aaa21b8e164b0
2026-12-12T08:29:28.9139933Z [GNUPG:] VALIDSIG F6ECB3762474EDA9D21B7022871920D1991BC93C 2024-04-25 1714057881 0 4 0 1 10 01 F6ECB3762474EDA9D21B7022871920D1991BC93C
2026-12-12T08:29:29.8497626Z BYTES noble.Packages.xz 1401160 2a6a199e1031a5c279cb346646d594993f35b1c03dd4a82aaa0323980dd92451
2026-12-12T08:29:30.0491435Z     raise ValueError(message)
2026-12-12T08:29:30.0491760Z ValueError: unbounded or trailing index data
2026-12-12T08:29:30.7064243Z SHA256 digest of uploaded artifact zip is e3ef36ece2e9e9be32c16b04c4cf57ff0f9a5b311de691977957c3692ce31cf2
2026-12-12T08:29:31.0153609Z Artifact host0-runtime-archive-audit.zip successfully finalized. Artifact ID 16607745911
2026-12-12T08:29:31.0155022Z Artifact host0-runtime-archive-audit has been successfully uploaded! Final size is 1573262 bytes. Artifact ID is 16607745911
```

Selected decoded R2 log:
```text
2026-12-12T08:30:14.9000955Z HISTORICAL_SNAPSHOT https://snapshot.ubuntu.com/ubuntu/20261210T200000Z
2026-12-12T08:30:14.9006065Z KEYRING_SHA256 80a36b0a6de2f69f49d2df75ef473ccde121e9e190b9ea01d20a4f63778d5c31
2026-12-12T08:30:14.9007402Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/dists/noble/InRelease
2026-12-12T08:30:16.2700584Z BYTES noble.InRelease 255850 cdb2f31d809f589719a53c6ad15f255b27569c4059542ada282aaa21b8e164b0
2026-12-12T08:30:16.2745711Z [GNUPG:] VALIDSIG F6ECB3762474EDA9D21B7022871920D1991BC93C 2024-04-25 1714057881 0 4 0 1 10 01 F6ECB3762474EDA9D21B7022871920D1991BC93C
2026-12-12T08:30:16.2751081Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/dists/noble/main/binary-amd64/by-hash/SHA256/2a6a199e1031a5c279cb346646d594993f35b1c03dd4a82aaa0323980dd92451
2026-12-12T08:30:18.2101553Z BYTES noble.Packages.xz 1401160 2a6a199e1031a5c279cb346646d594993f35b1c03dd4a82aaa0323980dd92451
2026-12-12T08:30:18.4391067Z SIGNED_INDEX_OK noble 2a6a199e1031a5c279cb346646d594993f35b1c03dd4a82aaa0323980dd92451
2026-12-12T08:30:18.4773073Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/dists/noble-updates/InRelease
2026-12-12T08:30:19.6950519Z BYTES noble-updates.InRelease 126125 415e18ee88bf97238cacfa9563f109401d11c34b1ce6d90ab23f8c4c427d0e39
2026-12-12T08:30:19.6987180Z [GNUPG:] VALIDSIG F6ECB3762474EDA9D21B7022871920D1991BC93C 2026-12-10 1796932676 0 4 0 1 10 01 F6ECB3762474EDA9D21B7022871920D1991BC93C
2026-12-12T08:30:19.6988154Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/dists/noble-updates/main/binary-amd64/by-hash/SHA256/bc8f0a169c5653cb2a2da16219c2782b40c6939022e4329b2e9924731eccb7d2
2026-12-12T08:30:21.9066083Z BYTES noble-updates.Packages.xz 1549424 bc8f0a169c5653cb2a2da16219c2782b40c6939022e4329b2e9924731eccb7d2
2026-12-12T08:30:22.1083073Z SIGNED_INDEX_OK noble-updates bc8f0a169c5653cb2a2da16219c2782b40c6939022e4329b2e9924731eccb7d2
2026-12-12T08:30:22.1508717Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/dists/noble-security/InRelease
2026-12-12T08:30:23.2447983Z BYTES noble-security.InRelease 126127 63525443e01f25f6e0bf85748daf48c9a6e161f96264bd8c96b9ce8bb29507d7
2026-12-12T08:30:23.2482386Z [GNUPG:] VALIDSIG F6ECB3762474EDA9D21B7022871920D1991BC93C 2026-12-10 1796930088 0 4 0 1 10 01 F6ECB3762474EDA9D21B7022871920D1991BC93C
2026-12-12T08:30:23.2483874Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/dists/noble-security/main/binary-amd64/by-hash/SHA256/19872f4229ae475424a04aff6e44ed49236b286271330e49542302175d7d376f
2026-12-12T08:30:25.1720427Z BYTES noble-security.Packages.xz 1309732 19872f4229ae475424a04aff6e44ed49236b286271330e49542302175d7d376f
2026-12-12T08:30:25.3543813Z SIGNED_INDEX_OK noble-security 19872f4229ae475424a04aff6e44ed49236b286271330e49542302175d7d376f
2026-12-12T08:30:25.3877059Z MISSING_EXACT_ROWS []
2026-12-12T08:30:25.3881633Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/pool/main/g/glibc/libc6_2.39-0ubuntu8.13_amd64.deb
2026-12-12T08:30:27.1807230Z BYTES libc6.deb 3265412 e6fe66bfd5bbb40043020611458689937464965f928832128bb952deb6c4e37f
2026-12-12T08:30:27.1821098Z PACKAGE_OK libc6 2.39-0ubuntu8.13 e6fe66bfd5bbb40043020611458689937464965f928832128bb952deb6c4e37f
2026-12-12T08:30:27.1822521Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/pool/main/e/expat/libexpat1_2.6.1-2ubuntu0.9_amd64.deb
2026-12-12T08:30:28.1063389Z BYTES libexpat1.deb 103734 a0e034d5f62655f7176c888da29ce30578513d8fdfebccad7d0bc3decae224c2
2026-12-12T08:30:28.1064011Z PACKAGE_OK libexpat1 2.6.1-2ubuntu0.9 a0e034d5f62655f7176c888da29ce30578513d8fdfebccad7d0bc3decae224c2
2026-12-12T08:30:28.1064788Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/pool/main/p/python3.12/libpython3.12-minimal_3.12.3-1ubuntu0.18_amd64.deb
2026-12-12T08:30:29.6425772Z BYTES libpython3.12-minimal.deb 840094 d79b8b27a0c92f47658ee72dd5c120063dba237c7d2e54c3748496ec867b17db
2026-12-12T08:30:29.6435352Z PACKAGE_OK libpython3.12-minimal 3.12.3-1ubuntu0.18 d79b8b27a0c92f47658ee72dd5c120063dba237c7d2e54c3748496ec867b17db
2026-12-12T08:30:29.6436876Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/pool/main/p/python3.12/libpython3.12-stdlib_3.12.3-1ubuntu0.18_amd64.deb
2026-12-12T08:30:31.3682712Z BYTES libpython3.12-stdlib.deb 2070686 25749b7d11d40a3ee0b0acb8d6def294e9cdf5910a11d10ddb9a0114bfeaa1f9
2026-12-12T08:30:31.3691379Z PACKAGE_OK libpython3.12-stdlib 3.12.3-1ubuntu0.18 25749b7d11d40a3ee0b0acb8d6def294e9cdf5910a11d10ddb9a0114bfeaa1f9
2026-12-12T08:30:31.3692627Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/pool/main/p/python3.12/python3.12-minimal_3.12.3-1ubuntu0.18_amd64.deb
2026-12-12T08:30:33.5165269Z BYTES python3.12-minimal.deb 2337872 b39f263f2d9e91a82b118b24d3ff16ddd4d1739b9c885972d52ca01185c21d2d
2026-12-12T08:30:33.5175221Z PACKAGE_OK python3.12-minimal 3.12.3-1ubuntu0.18 b39f263f2d9e91a82b118b24d3ff16ddd4d1739b9c885972d52ca01185c21d2d
2026-12-12T08:30:33.5398655Z PYTHON_PAYLOAD_SHA256 6aadb2fdb67d93edade833a074619e6be6b060d25ef47b0cebb6f0aa952bd410
2026-12-12T08:30:33.5399047Z OWNER_RELAYED_PYTHON_SHA256 6aadb2fdb67d93edade833a074619e6be6b060d25ef47b0cebb6f0aa952bd410
2026-12-12T08:30:33.5399448Z INTERPRETER_PAYLOAD_MATCH
2026-12-12T08:30:33.5399947Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/pool/main/s/systemd/systemd_255.4-1ubuntu8.18_amd64.deb
2026-12-12T08:30:35.6675671Z BYTES systemd.deb 3474856 ba37e7dc1e33690d94a1063543d27f9b17c013a20791c3315b2423fbf9e7ae7b
2026-12-12T08:30:35.6690457Z PACKAGE_OK systemd 255.4-1ubuntu8.18 ba37e7dc1e33690d94a1063543d27f9b17c013a20791c3315b2423fbf9e7ae7b
2026-12-12T08:30:35.6691725Z FETCH https://snapshot.ubuntu.com/ubuntu/20261210T200000Z/pool/main/z/zlib/zlib1g_1.3.dfsg-3.1ubuntu2.3_amd64.deb
2026-12-12T08:30:36.6734818Z BYTES zlib1g.deb 63158 376249c8de139568221dbb242318cc8cb8f02299e3a62b7432948e1754fbddf9
2026-12-12T08:30:36.6735403Z PACKAGE_OK zlib1g 1:1.3.dfsg-3.1ubuntu2.3 376249c8de139568221dbb242318cc8cb8f02299e3a62b7432948e1754fbddf9
2026-12-12T08:30:36.6742145Z HISTORICAL_PACKAGE_ARCHIVE_AUDIT_OK
2026-12-12T08:30:38.2438351Z SHA256 digest of uploaded artifact zip is ab646b49b80787f0fe69bf48faee6a94e59410b6f4b192aa900a96d851ed5595
2026-12-12T08:30:38.6490224Z Artifact host0-runtime-archive-audit.zip successfully finalized. Artifact ID 16606614789
2026-12-12T08:30:38.6490745Z Artifact host0-runtime-archive-audit has been successfully uploaded! Final size is 4575150 bytes. Artifact ID is 16606614789
```

Remaining: independently compare installed stdlib and dynamic dependency closure, including imported native modules and startup files, against an authenticated reference or explicitly reviewed trusted-host assumptions; actual boot/task/authority, staging/layer and external terminal evidence. No base-image publisher-trust decision supplied. PREVIEW_SOURCE_READY remains false. No guest operations or LAB-0, no promotion. Preserve exact reference before further integration.
