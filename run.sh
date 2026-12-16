#!/usr/bin/env bash

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export PYTHONPATH="${SCRIPT_DIR}/src:${PYTHONPATH}"

if [ "$1" = "assemble" ]; then
    shift
    python3 -m main assemble "$@"
elif [ "$1" = "interpret" ]; then
    shift
    python3 -m main interpret "$@"
elif [ "$1" = "test" ]; then
    shift
    python3 -m unittest discover -s tests -v
else
    echo "Usage: ./run.sh {assemble|interpret|test} [args]"
    exit 1
fi
