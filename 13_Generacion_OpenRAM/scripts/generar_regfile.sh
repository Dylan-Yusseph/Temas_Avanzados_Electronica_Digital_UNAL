#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

PRACTICA="$(pwd)"
DEPENDENCIA="$(realpath ../.deps/openram)"

mkdir -p macros/regfile
mkdir -p evidencias/tmp_regfile

podman run --rm \
--network=none \
-v "$DEPENDENCIA:/work:Z" \
-v "$PRACTICA:/practice:Z" \
-v "$HOME/.volare:/pdk:ro" \
-v "$PRACTICA/evidencias/tmp_regfile:/tmp:Z" \
-e PDK_ROOT=/pdk \
-e PDKPATH=/pdk/sky130A \
-e HOME=/tmp/container-home \
-e PYTHONDONTWRITEBYTECODE=1 \
-e OPENRAM_HOME=/work/build/openram-src/compiler \
-e OPENRAM_TECH=/work/build/openram-src/technology \
-w /practice/macros/regfile \
--entrypoint bash \
localhost/femto-librelane:2.4.2 \
-c '
mkdir -p "$HOME"

export PATH="/work/build/openram-venv/bin:$PATH"

export PYTHONPATH="/work/build/openram-src/compiler:${PYTHONPATH:-}"


# Corregir bibliotecas dinamicas de Python.


ZLIBDIR=""

for lib in /nix/store/*/lib/libz.so.1; do
    [ -f "$lib" ] || continue
    ZLIBDIR="$(dirname "$lib")"
    break
done

if [ -z "$ZLIBDIR" ]; then
    echo "ERROR: Zlib no encontrada"
    exit 1
fi

export LD_LIBRARY_PATH="$ZLIBDIR${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

echo "Biblioteca Zlib: $ZLIBDIR"

LIBDIR=""

for lib in /nix/store/*/lib/libstdc++.so.6; do

    [ -f "$lib" ] || continue

    candidato="$(dirname "$lib")"

    if LD_LIBRARY_PATH="$candidato${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"         python3 -c "import numpy, scipy, sklearn"; then

        LIBDIR="$candidato"
        break

    fi

done

if [ -z "$LIBDIR" ]; then
    echo "ERROR: No se encontro una biblioteca compatible"
    exit 1
fi

export LD_LIBRARY_PATH="$LIBDIR${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

echo "Biblioteca C++: $LIBDIR"

python3 -c "import numpy, scipy, sklearn; print(\"DEPENDENCIAS PYTHON OK\")" || exit 1

python3 /work/build/openram-src/sram_compiler.py \
-k /practice/config/sram_32x32_1rw1r_config.py
'

