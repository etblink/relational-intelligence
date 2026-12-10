"""Acquire only the three public Docker registry documents pinned for HOST-0."""

import argparse
import http.client
import json
import sys
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

from supervisor_preflight import (
    BASE_CONFIG,
    BASE_INDEX,
    BASE_MANIFEST,
    INDEX_TYPE,
    MANIFEST_TYPES,
    MAX_DOCUMENT_BYTES,
    verify_base_documents,
)

REGISTRY = "https://registry-1.docker.io/v2/library/ubuntu"
AUTH_URL = "https://auth.docker.io/token?" + urlencode({
    "service": "registry.docker.io",
    "scope": "repository:library/ubuntu:pull",
})
REQUEST_TIMEOUT = 10
MAX_BLOB_REDIRECTS = 2


class NoRedirect(HTTPRedirectHandler):
    """Leave redirects to the bounded reader instead of draining their body."""

    def redirect_request(self, request, fp, code, msg, headers, newurl):
        return None


def _get(opener, url, accept, *, token=None, cap=MAX_DOCUMENT_BYTES, redirects=0):
    for attempt in range(redirects + 1):
        request = Request(url, headers={"Accept": accept, "Accept-Encoding": "identity"})
        if token is not None:
            request.add_unredirected_header("Authorization", "Bearer " + token)
        try:
            with opener.open(request, timeout=REQUEST_TIMEOUT) as response:
                if (response.status != 200
                        or response.headers.get("Content-Encoding") not in (None, "identity")):
                    raise ValueError("unexpected registry response")
                raw = response.read(cap + 1)
            if not raw or len(raw) > cap:
                raise ValueError("unexpected registry body size")
            return raw
        except HTTPError as exc:
            with exc:
                location = exc.headers.get("Location")
                if attempt == redirects or exc.code not in (301, 302, 303, 307, 308):
                    raise
                if not location:
                    raise ValueError("missing registry redirect location") from None
                url = urljoin(url, location)
                target = urlsplit(url)
                if target.scheme != "https" or not target.hostname or target.username is not None:
                    raise ValueError("unexpected registry redirect") from None
            token = None


def acquire_base_documents(opener):
    raw = _get(opener, AUTH_URL, "application/json", cap=64 * 1024)
    auth = json.loads(raw)
    token = auth.get("token") if isinstance(auth, dict) else None
    if (not isinstance(token, str) or not token or not token.isascii()
            or not token.isprintable() or any(char.isspace() for char in token)):
        raise ValueError("unexpected public token response")
    index = _get(opener, REGISTRY + "/manifests/" + BASE_INDEX, INDEX_TYPE, token=token)
    manifest = _get(opener, REGISTRY + "/manifests/" + BASE_MANIFEST,
                    ", ".join(MANIFEST_TYPES), token=token)
    config = _get(opener, REGISTRY + "/blobs/" + BASE_CONFIG,
                  "application/octet-stream", token=token, redirects=MAX_BLOB_REDIRECTS)
    verify_base_documents(index, manifest, config)
    return index, manifest, config


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new private directory for verified response bodies")
    output = parser.parse_args().output
    if output.exists():
        parser.error("output directory already exists")
    try:
        bodies = acquire_base_documents(build_opener(NoRedirect()))
        output.mkdir(mode=0o700)
        for name, raw in zip(("index.json", "manifest.json", "config.json"), bodies):
            with (output / name).open("xb") as stream:
                stream.write(raw)
    except HTTPError as exc:
        print(f"Registry metadata retrieval stopped (HTTP {exc.code}).", file=sys.stderr)
        return 1
    except (OSError, ValueError, RecursionError, http.client.HTTPException) as exc:
        print(f"Registry metadata retrieval stopped ({type(exc).__name__}).", file=sys.stderr)
        return 1
    print("Verified exact public base registry documents.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
