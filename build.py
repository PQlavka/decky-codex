"""Build the standard ZIP and, with --full, the offline CLI bundle."""
import argparse
import hashlib
from pathlib import Path, PurePosixPath
import shutil
import subprocess
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
CACHE = ROOT / ".cache"
OUTPUT = ROOT / "release"
MODEL = "vosk-model-small-ru-0.22"
CLI = "codex-package-x86_64-unknown-linux-musl.tar.gz"
FILES = ("LICENSE", "ROADMAP.md", "README.md", "THIRD_PARTY_NOTICES.md", "main.py", "speech.py",
         "package.json", "plugin.json", "dist/index.js", "vendor/Apache-2.0.txt",
         "assets/banner.png", "assets/voice.gif", "assets/chat-en.png", "assets/chat-ru.png",
         "assets/settings-en.png", "assets/settings-ru.png")


def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def asset(name, expected, *urls):
    path = CACHE / name
    if path.exists() and digest(path) == expected:
        return path
    tmp = path.with_suffix(".part")
    for url in urls:
        result = subprocess.run(["curl", "-q", "--proto", "=https", "--proto-redir",
                                 "=https", "-fsSL", "--retry", "2", "--connect-timeout",
                                 "15", "--max-time", "900", "-o", str(tmp), url])
        if not result.returncode and digest(tmp) == expected:
            tmp.replace(path)
            return path
        tmp.unlink(missing_ok=True)
    raise SystemExit(f"Cannot download or verify {name}")


def add(archive, name, data, compress=True):
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts or "\\" in name:
        raise ValueError(f"Invalid entry {name}")
    entry = ZipInfo(f"DeckyCodex/{path}", date_time=(2026, 1, 1, 0, 0, 0))
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    entry.compress_type = ZIP_DEFLATED if compress else ZIP_STORED
    archive.writestr(entry, data)


def build(full):
    CACHE.mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)
    engine = asset("vosk.whl",
        "25e025093c4399d7278f543568ed8cc5460ac3a4bf48c23673ace1e25d26619f",
        "https://files.pythonhosted.org/packages/fc/ca/83398cfcd557360a3d7b2d732aee1c5f6999f68618d1645f38d53e14c9ff/vosk-0.3.45-py3-none-manylinux_2_12_x86_64.manylinux2010_x86_64.whl")
    model = asset(MODEL + ".zip",
        "961d5ff98a17f4aa6de69864d0aa71fa5bac682301d2b5d17a3f24c5c99a46d4",
        f"https://alphacephei.com/vosk/models/{MODEL}.zip")
    standard = OUTPUT / "DeckyCodex.zip"
    with ZipFile(standard, "w") as archive:
        for name in FILES:
            add(archive, name, (ROOT / name).read_bytes())
        with ZipFile(engine) as wheel:
            add(archive, "vendor/libvosk.so", wheel.read("vosk/libvosk.so"))
        with ZipFile(model) as source:
            for name in sorted(source.namelist()):
                if name.startswith(MODEL + "/") and not name.endswith("/"):
                    add(archive, "vendor/" + name, source.read(name))
    artifacts = [standard]
    if full:
        cli = asset(CLI,
            "2cb8bcc392ab7d5a18e767bbd7350fbd88d499ada25d6ba7baaf33dc10b70cb2",
            f"https://releases.openai.com/codex/releases/0.180.0/{CLI}",
            f"https://github.com/openai/codex/releases/download/rust-v0.180.0/{CLI}")
        bundle = OUTPUT / "DeckyCodex-Full.zip"
        shutil.copyfile(standard, bundle)
        with ZipFile(bundle, "a") as archive:
            add(archive, "vendor/" + CLI, cli.read_bytes(), compress=False)
        artifacts.append(bundle)
    checksums = "".join(f"{digest(p)}  {p.name}\n" for p in artifacts)
    (OUTPUT / "SHA256SUMS").write_text(checksums)
    print(checksums, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="also bundle Codex CLI")
    build(parser.parse_args().full)
