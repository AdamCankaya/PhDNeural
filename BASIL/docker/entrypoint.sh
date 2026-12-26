#!/bin/sh
set -eu
# No data directory, alternate scripts, user arguments or downloader are supported.
if [ "$#" -ne 0 ]; then
    echo "P0: external inputs and legacy commands refused" >&2
    exit 64
fi
umask 077
exec /usr/local/bin/python -IB /opt/basil/run_integrity.py synthetic
