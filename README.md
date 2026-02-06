# harfbuzz 8.4.0 (Major v8)

VFX Platform 2025 compatible build package for harfbuzz.

## Package Information

- **Package Name**: harfbuzz
- **Version**: 8.4.0
- **Major Version**: 8
- **Repository**: vfxplatform-2025/harfbuzz-8
- **Description**: OpenType text shaping engine

## Build Instructions

```bash
rez-build -i
```

## Package Structure

```
harfbuzz/
├── 8.4.0/
│   ├── package.py      # Rez package configuration
│   ├── rezbuild.py     # Build script
│   ├── get_source.sh   # Source download script (if applicable)
│   └── README.md       # This file
```

## Installation

When built with `install` target, installs to: `/core/Linux/APPZ/packages/harfbuzz/8.4.0`

## Version Strategy

This repository contains **Major Version 8** of harfbuzz. Different major versions are maintained in separate repositories:

- Major v8: `vfxplatform-2025/harfbuzz-8`

## VFX Platform 2025

This package is part of the VFX Platform 2025 initiative, ensuring compatibility across the VFX industry standard software stack.
