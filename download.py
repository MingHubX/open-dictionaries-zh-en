"""Download selected release archives and check their SHA-256 hashes (Python 3.10+)."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def check(path, item):
    return (path.is_file() and path.stat().st_size == item["bytes"]
            and digest(path) == item["sha256"])


def fetch(item, directory, verify_only=False):
    target = directory / item["filename"]
    if target.name != item["filename"] or not target.name.endswith(".zip"):
        raise ValueError("清单中的文件名无效")
    if target.exists():
        if check(target, item):
            return "已校验"
        raise ValueError(f"校验失败，已保留原文件。请先移走 {target} 再重试")
    if verify_only:
        raise FileNotFoundError(target)
    directory.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        part = Path(tmp) / "download.part"
        if shutil.which("curl"):
            subprocess.run(["curl", "-q", "--fail", "--silent", "--show-error",
                            "--location", "--retry", "3", "--connect-timeout", "20",
                            "--proto", "=https", "--output", str(part), item["url"]], check=True)
        else:
            with urlopen(item["url"], timeout=90) as response, part.open("wb") as stream:
                shutil.copyfileobj(response, stream)
        if not check(part, item):
            raise ValueError("下载文件的大小或 SHA-256 不匹配")
        # Exclusive creation avoids replacing another download in the same directory.
        with part.open("rb") as src, target.open("xb") as out:
            shutil.copyfileobj(src, out)
    return "已下载并校验"


def main():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))["packages"]
    cli = argparse.ArgumentParser(description="按方向或编号下载完整词典包。无参数时打印目录。")
    cli.add_argument("selectors", nargs="*", metavar="ID", help="词典编号、zh-en、en-zh、zh-zh、en-en 或 all")
    cli.add_argument("--out", default=Path("downloads"), type=Path, help="目标目录")
    cli.add_argument("--verify", action="store_true", help="只校验本地文件，不联网")
    cli.add_argument("--open-only", action="store_true", help="跳过禁止改作和公版电子书分区")
    args = cli.parse_args()
    keys = set(args.selectors)
    invalid = keys - {v[k] for v in catalog for k in ("id", "pair")} - {"all"}
    if invalid:
        cli.error("找不到 " + ", ".join(sorted(invalid)))
    errors = 0
    for p in catalog:
        if args.open_only and p["category"] != "open":
            continue
        if keys and not keys.intersection({p["id"], p["pair"], "all"}):
            continue
        if not keys:
            print(f'{p["id"]:27} {p["pair"]} {p["bytes"]/1e6:6.2f} MB  {p["title"]}  [{p["license"]}]')
            continue
        try:
            print(p["id"], fetch(p, args.out, args.verify), flush=True)
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            print(p["id"], error, file=sys.stderr)
            errors += 1
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
