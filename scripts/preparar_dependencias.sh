#!/usr/bin/env bash

set -eu

cd "$(dirname "$0")/.."

mkdir -p .deps

if [ ! -d .deps/openram/.git ]; then
    git clone --no-checkout \
    "${OPENRAM_REPO:-https://github.com/dvillamor0/femto_UN.git}" \
    .deps/openram
fi

git -C .deps/openram checkout --detach \
90761b265736f8d5d453cda2a2f1c1697db25343

echo "Dependencias OpenRAM preparadas."
