# -*- coding: utf-8 -*-
name = "harfbuzz"
version = "8.4.0"
authors = ["Behdad Esfahbod"]
description = "OpenType text shaping engine"

requires = [
    "freetype-2.13.2"
]

build_requires = [
    "gcc-11.5.0",
    "meson-1.3.0",
    "ninja-1.11.1",
]

build_command = "python {root}/rezbuild.py install"

def commands():
    env.PATH.prepend("{root}/bin")
    env.LD_LIBRARY_PATH.prepend("{root}/lib64")
    env.PKG_CONFIG_PATH.prepend("{root}/lib64/pkgconfig")

