"""Read-only historical Ubuntu archive audit, off guest. No package installation.

Verify the historical signature and SHA256 chain, compare exact package
payloads, and hash only the regular interpreter member. Historical snapshot
authenticity is not current security freshness or installed dependency closure.
"""
import hashlib
import lzma
import re
import subprocess
import sys
import tarfile
import tempfile
import urllib.request
from pathlib import Path

from preview_startup import GUEST_PACKAGES

SNAPSHOT = "https://snapshot.ubuntu.com/ubuntu/20261210T200000Z"
KEYRING = "/usr/share/keyrings/ubuntu-archive-keyring.gpg"
FINGERPRINT = "F6ECB3762474EDA9D21B7022871920D1991BC93C"
POCKETS = ("noble", "noble-updates", "noble-security")
INDEX = "main/binary-amd64/Packages.xz"
GUEST_HASH = "6aadb2fdb67d93edade833a074619e6be6b060d25ef47b0cebb6f0aa952bd410"
MAX_DOWNLOAD = 64 * 1024 * 1024


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def download(url, path, limit=MAX_DOWNLOAD):
    print("FETCH", url, flush=True)
    with urllib.request.urlopen(url, timeout=35) as response:
        raw = response.read(limit + 1)
    require(0 < len(raw) <= limit, "download size outside bound")
    path.write_bytes(raw)
    print("BYTES", path.name, len(raw), sha(raw), flush=True)
    return raw


def signed_index(pocket, out):
    prefix = SNAPSHOT + "/dists/" + pocket
    release = out / (pocket + ".InRelease")
    download(prefix + "/InRelease", release, 2 * 1024 * 1024)
    verified = out / (pocket + ".Release")
    run = subprocess.run(["gpgv", "--keyring", KEYRING, "--status-fd", "1",
                          "--output", str(verified), str(release)],
                         capture_output=True, timeout=30)
    (out / (pocket + ".gpg-status")).write_bytes(run.stdout + run.stderr)
    print(run.stdout.decode("ascii", errors="replace"), flush=True)
    require(run.returncode == 0, "InRelease signature failed")
    signers = [line.split()[2] for line in run.stdout.decode("ascii").splitlines()
               if line.startswith("[GNUPG:] VALIDSIG ")]
    require(FINGERPRINT in signers, "required Ubuntu archive signer absent")
    body = verified.read_text(encoding="utf-8")
    require(re.search(r"^Codename: noble$", body, re.M) is not None, "wrong codename")
    require(re.search(r"^Suite: " + re.escape(pocket) + r"$", body, re.M) is not None, "wrong suite")
    section = body.split("\nSHA256:\n", 1)
    require(len(section) == 2, "missing SHA256 section")
    rows = []
    for line in section[1].splitlines():
        if not line.startswith(" "):
            break
        parts = line.split()
        if len(parts) == 3 and parts[2] == INDEX:
            rows.append(parts)
    require(len(rows) == 1, "missing/ambiguous index")
    digest, size, _ = rows[0]
    require(re.fullmatch(r"[a-f0-9]{64}", digest) is not None and 0 < int(size) <= MAX_DOWNLOAD,
            "invalid signed index size/digest")
    index = download(prefix + "/main/binary-amd64/by-hash/SHA256/" + digest,
                     out / (pocket + ".Packages.xz"))
    require(len(index) == int(size) and sha(index) == digest, "signed index mismatch")
    # Ubuntu indexes may use concatenated XZ streams and stream padding.
    # Validate the complete signed compressed file, then read with a cap.
    index_path = out / (pocket + ".Packages.xz")
    subprocess.run(["xz", "--test", "--memlimit-decompress=256MiB", str(index_path)],
                   check=True, timeout=45)
    with lzma.open(index_path, "rb") as decoder:
        plain = decoder.read(192 * 1024 * 1024 + 1)
    require(len(plain) <= 192 * 1024 * 1024, "unbounded index data")
    print("SIGNED_INDEX_OK", pocket, digest, flush=True)
    return plain.decode("utf-8")


def package_rows(index, pocket):
    needed = {name.split(":")[0]: version for name, version in GUEST_PACKAGES.items()}
    found = {}
    for stanza in index.split("\n\n"):
        row = {}
        for line in stanza.splitlines():
            if not line or line.startswith((" ", "\t")):
                continue
            key, sep, value = line.partition(": ")
            if sep:
                require(key not in row, "duplicate index field")
                row[key] = value
        name = row.get("Package")
        if name not in needed or row.get("Version") != needed[name] or row.get("Architecture") != "amd64":
            continue
        require(name not in found, "duplicate exact package row")
        filename = row.get("Filename", "")
        require(re.fullmatch(r"pool/main/[A-Za-z0-9+./_~%-]+\.deb", filename) is not None
                and ".." not in filename.split("/"), "invalid package path")
        require(re.fullmatch(r"[a-f0-9]{64}", row.get("SHA256", "")) is not None,
                "missing package SHA256")
        require(0 < int(row["Size"]) <= MAX_DOWNLOAD, "invalid package size")
        found[name] = (pocket, row, stanza)
    return found


def interpreter_digest(deb):
    # dpkg-deb only decompresses the data archive; no maintainer scripts.
    with tempfile.TemporaryFile() as stream:
        subprocess.run(["dpkg-deb", "--fsys-tarfile", str(deb)], stdout=stream,
                       check=True, timeout=45)
        stream.seek(0)
        hashes = []
        with tarfile.open(fileobj=stream, mode="r:") as tar:
            for member in tar:
                if member.name.removeprefix("./") == "usr/bin/python3.12":
                    require(member.isfile() and member.size <= 32 * 1024 * 1024, "interpreter not regular")
                    with tar.extractfile(member) as source:
                        hashes.append(sha(source.read()))
        require(len(hashes) == 1, "ambiguous interpreter member")
        return hashes[0]


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    print("HISTORICAL_SNAPSHOT", SNAPSHOT, flush=True)
    print("KEYRING_SHA256", sha(Path(KEYRING).read_bytes()), flush=True)
    found = {}
    for pocket in POCKETS:
        rows = package_rows(signed_index(pocket, out), pocket)
        for name, value in rows.items():
            if name in found:
                require(all(found[name][1][key] == value[1][key]
                            for key in ("SHA256", "Size", "Filename")),
                        "conflicting exact rows")
            found[name] = value
    missing = {name.split(":")[0] for name in GUEST_PACKAGES} - set(found)
    print("MISSING_EXACT_ROWS", sorted(missing), flush=True)
    with tempfile.TemporaryDirectory() as temp:
        for name, (pocket, row, stanza) in sorted(found.items()):
            (out / (name + ".index-row")).write_text(pocket + "\n" + stanza + "\n")
            path = Path(temp) / (name + ".deb")
            raw = download(SNAPSHOT + "/" + row["Filename"], path)
            require(len(raw) == int(row["Size"]) and sha(raw) == row["SHA256"],
                    "payload differs from signed index")
            print("PACKAGE_OK", name, row["Version"], row["SHA256"], flush=True)
            if name == "python3.12-minimal":
                digest = interpreter_digest(path)
                print("PYTHON_PAYLOAD_SHA256", digest, flush=True)
                print("OWNER_RELAYED_PYTHON_SHA256", GUEST_HASH, flush=True)
                require(digest == GUEST_HASH, "guest-relayed interpreter hash differs")
                print("INTERPRETER_PAYLOAD_MATCH", flush=True)
    require(not missing, "exact package versions unavailable at selected snapshot")
    print("HISTORICAL_PACKAGE_ARCHIVE_AUDIT_OK", flush=True)


if __name__ == "__main__":
    main()
