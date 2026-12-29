#!/usr/bin/env python3
"""安装或更新银小泰角色技能。仅使用 Python 3 标准库，无需联网。"""
import argparse
from datetime import datetime
from hashlib import sha256
import os
from pathlib import Path
import re
import shutil
import sys
from tempfile import TemporaryDirectory, mkdtemp

NAME = "yinxiaotai-character"
VERSION = "0.4.0"
ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "skills" / NAME
MANIFEST_SHA256 = "6e09968650b4b2f1b80fe8ed826004cf7dcae395cae8d2054d8e05bbd862f550"


def linked(path):
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def digest(path):
    result = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def read_manifest():
    text = (ROOT / "SHA256SUMS").read_text(encoding="utf-8")
    expected = {}
    for line in text.splitlines():
        checksum, sep, name = line.partition("  ")
        if (not sep or not re.fullmatch("[a-f0-9]{64}", checksum) or name in expected
                or "\\" in name or ":" in name or "\0" in name
                or any(part in ("", ".", "..", ".git") for part in name.split("/"))):
            raise ValueError("清单包含无效路径、摘要或重复项。")
        expected[name] = checksum
    if len(expected) != 49 or sha256(text.encode("utf-8")).hexdigest() != MANIFEST_SHA256:
        raise ValueError("SHA256SUMS 和当前版本不匹配，请核对仓库版本。")
    return expected


def verify_source(expected):
    if linked(SOURCE.parent) or linked(SOURCE):
        raise ValueError("技能源目录不能是链接。")
    for name, checksum in expected.items():
        path = SOURCE
        for part in name.split("/"):
            path = path / part
            if linked(path):
                raise ValueError(f"源目录中存在链接：{path}")
        if not path.is_file() or digest(path) != checksum:
            raise ValueError(f"源文件缺失或校验失败：{name}")


def matches(folder, expected):
    if not folder.is_dir() or linked(folder):
        return False
    actual = {}
    for path in folder.rglob("*"):
        if linked(path):
            return False
        if path.is_dir():
            continue
        name = path.relative_to(folder).as_posix()
        if name not in expected or not path.is_file():
            return False
        actual[name] = digest(path)
    return actual == expected


def install(expected):
    home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()
    skills = home / "skills"
    target = skills / NAME
    backups = home / "skill-backups"
    if any(linked(p) for p in (skills, target, backups)):
        raise ValueError("安装路径或备份路径为链接，请核对实际目录。")
    if target.exists() and not target.is_dir():
        raise ValueError(f"目标路径已被文件占用：{target}")
    if matches(target, expected):
        print(f"银小泰 {VERSION} 已安装，全部文件一致，无需重复安装。\n{target}")
        return
    if target == SOURCE or target in ROOT.parents or target == ROOT:
        raise ValueError("仓库与目标目录重叠，请从独立的仓库目录运行。")

    skills.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".yinxiaotai-stage-", dir=str(home)) as temp:
        stage = Path(temp) / NAME
        for name in expected:
            dest = stage / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(SOURCE / name, dest)
        if not matches(stage, expected):
            raise ValueError("临时目录校验失败，原安装未改动。")

        backup = None
        if target.exists():
            backups.mkdir(exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            backup = Path(mkdtemp(prefix=f"{NAME}-{stamp}-", dir=str(backups))) / NAME
            print(f"旧版备份位置：{backup}")
            target.rename(backup)
        try:
            stage.rename(target)
            if not matches(target, expected):
                raise ValueError("安装后校验失败。")
        except BaseException:
            if not stage.exists() and target.exists():
                target.rename(stage)
            if backup is not None:
                backup.rename(target)
            raise
    print(f"银小泰 {VERSION} 安装完成，拟人版 V2 和卡通版共 {len(expected)} 个文件校验通过。\n{target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify-only", action="store_true", help="只验证仓库内容，不写入技能目录")
    args = parser.parse_args()
    expected = read_manifest()
    verify_source(expected)
    if args.verify_only:
        print(f"银小泰 {VERSION} 的 {len(expected)} 个源文件均已通过校验。")
    else:
        install(expected)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as exc:
        sys.exit(f"安装未完成。{exc}")
