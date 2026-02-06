# -*- coding: utf-8 -*-
import os
import sys
import shutil
import subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, cwd=cwd, shell=True, check=True)

def clean_build_dir(build_path):
    if os.path.exists(build_path):
        print(f"🧹 Cleaning build directory (preserve *.rxt): {build_path}")
        for item in os.listdir(build_path):
            if item.endswith(".rxt"):
                continue
            path = os.path.join(build_path, item)
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)

def ensure_source(version, source_path):
    src = os.path.join(source_path, "source", f"harfbuzz-{version}")
    if not os.path.isdir(src):
        print(f"🔁 Source missing: {src}, running get_source.sh…")
        run_cmd(f"bash {os.path.join(source_path, 'get_source.sh')}", cwd=source_path)
    else:
        print(f"✅ Source present: {src}")
    return src

def copy_package_py(source_path, install_root):
    src = os.path.join(source_path, "package.py")
    dst = os.path.join(install_root, "package.py")
    if os.path.isfile(src):
        print(f"📄 Copying package.py → {dst}")
        shutil.copy(src, dst)

def write_build_marker(build_root):
    marker = os.path.join(build_root, "build.rxt")
    print(f"📝 Touching build marker: {marker}")
    open(marker, "a").close()

def build(source_path, build_path, install_path, targets):
    version = os.environ.get("REZ_BUILD_PROJECT_VERSION", "8.4.0")
    src_dir = ensure_source(version, source_path)
    meson_build = os.path.join(build_path, "meson")

    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/harfbuzz/{version}"
        shutil.rmtree(install_root, ignore_errors=True)
    else:
        install_root = install_path

    clean_build_dir(build_path)
    os.makedirs(meson_build, exist_ok=True)

    run_cmd(f"meson setup {meson_build} {src_dir} "
            f"--prefix={install_root} --buildtype=release "
            "-Dtests=disabled -Dbenchmark=disabled")
    run_cmd(f"ninja -C {meson_build}")

    if "install" in targets:
        run_cmd(f"ninja -C {meson_build} install")
        copy_package_py(source_path, install_root)
        write_build_marker(build_path)

    print(f"✅ HarfBuzz {version} build & install completed: {install_root}")

if __name__ == "__main__":
    build(
        source_path  = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path   = os.environ["REZ_BUILD_PATH"],
        install_path = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets      = sys.argv[1:]
    )

