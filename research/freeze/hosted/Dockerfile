# Screening build only. Package versions are observed, not frozen.
FROM ubuntu@sha256:b7521181b30c566b297c6b60a0a59124213353c05552c67c76285ffef2866486
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends python3 iproute2 && rm -rf /var/lib/apt/lists/*
COPY probe.py /probe.py
USER 65534:65534
WORKDIR /
