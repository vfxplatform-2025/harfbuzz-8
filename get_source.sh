#!/bin/bash
set -e

VERSION=8.4.0
TAR_NAME=harfbuzz-${VERSION}.tar.xz
URL=https://github.com/harfbuzz/harfbuzz/releases/download/${VERSION}/${TAR_NAME}

mkdir -p source
cd source

if [ ! -f "$TAR_NAME" ]; then
    echo "⬇️ Downloading harfbuzz ${VERSION}"
    wget "$URL" -O "$TAR_NAME"
fi

if [ ! -d "harfbuzz-${VERSION}" ]; then
    echo "📦 Extracting..."
    tar -xJf "$TAR_NAME"
fi

echo "✅ harfbuzz source ready at source/harfbuzz-${VERSION}"

