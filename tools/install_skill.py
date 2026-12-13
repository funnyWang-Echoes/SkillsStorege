"""Install or update one upstream Skill in the untracked install directory (other-Skills/).

The Skill is written complete and byte for byte as stored upstream: nothing is stripped
and no line-ending conversion is applied (blobs are read through ``git cat-file``), so
upstream shell scripts keep working now that the directory is outside git. Nothing here
touches the git index.

Usage:
    python tools/install_skill.py ConardLi/garden-skills --path skills/figure-studio
    python tools/install_skill.py elvarofficial/teardown
    python tools/install_skill.py hugohe3/ppt-master --path skills/ppt-master --from <clone>

Record the reported commit in the install table of Readme.md afterwards.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ID = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")
NAME_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")
# Carried over from the previous copy only when upstream does not ship the same path.
RUNTIME_STATE = ("tmp", ".env")
# Dropped on update because the Skill's own setup step re-creates them against current sources.
BUILD_DEPENDENCIES = ("node_modules",)
UNSAFE_ON_WINDOWS = re.compile(r'[<>:"|?*\x00-\x1f]')


def git(*args: str, cwd: Path) -> str:
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True)
    if result.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed:\n{result.stderr.decode('utf-8', 'replace').strip()}")
    return result.stdout.decode("utf-8", "surrogateescape")


def fs(path: Path) -> str:
    """Absolute path that Python can still open past MAX_PATH on Windows."""
    text = str(path.absolute())
    if os.name == "nt" and len(text) > 240 and not text.startswith("\\\\?\\"):
        return "\\\\?\\" + text
    return text


def download(repo: str, ref: str | None, path: str, into: Path) -> None:
    options = ["clone", "--quiet", "--depth", "1"]
    if ref:
        options += ["--branch", ref]
    home = Path(tempfile.gettempdir())
    if path != ".":
        # Only the Skill's blobs are fetched; large monorepos stay cheap.
        try:
            git(*options, "--filter=blob:none", "--sparse", f"https://github.com/{repo}.git", str(into), cwd=home)
            git("sparse-checkout", "set", path, cwd=into)
            return
        except RuntimeError:
            if into.exists():
                shutil.rmtree(fs(into), ignore_errors=True)
    git(*options, f"https://github.com/{repo}.git", str(into), cwd=home)


def write_blobs(clone: Path, path: str, out: Path) -> tuple[int, int, list[str]]:
    """Write every blob under `path` at HEAD into `out`; return (files, bytes, notes)."""
    listing = ["ls-tree", "-r", "-z", "HEAD"] + ([] if path == "." else ["--", path])
    prefix = "" if path == "." else path.strip("/") + "/"
    out.mkdir(parents=True)
    files = total = 0
    notes: list[str] = []
    with subprocess.Popen(["git", "cat-file", "--batch"], cwd=clone, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as stream:
        assert stream.stdin and stream.stdout
        for record in git(*listing, cwd=clone).split("\0"):
            if not record:
                continue
            meta, name = record.split("\t", 1)
            mode, _kind, blob_id = meta.split()
            if not name.startswith(prefix) or ".." in name.split("/") or UNSAFE_ON_WINDOWS.search(name):
                raise RuntimeError(f"refusing unsafe path from upstream tree: {name!r}")
            stream.stdin.write(blob_id.encode() + b"\n")
            stream.stdin.flush()
            header = stream.stdout.readline().split()
            size = int(header[2])
            data = stream.stdout.read(size)
            stream.stdout.read(1)
            if len(data) != size:
                raise RuntimeError(f"short read for blob {blob_id}")
            if mode == "160000":
                notes.append(f"skipped submodule {name}")
                continue
            target = out / name[len(prefix):]
            try:
                target.relative_to(out)
            except ValueError as error:
                raise RuntimeError(f"refusing path outside the install directory: {name!r}") from error
            target.parent.mkdir(parents=True, exist_ok=True)
            with open(fs(target), "wb") as handle:
                handle.write(data)
            if mode == "120000":
                notes.append(f"symlink stored as a plain file: {name}")
            files += 1
            total += size
    return files, total, notes


def carry_runtime_state(previous: Path, incoming: Path) -> list[str]:
    kept = []
    for item in RUNTIME_STATE:
        source = previous / item
        if source.exists() and not (incoming / item).exists():
            if source.is_dir():
                shutil.copytree(fs(source), fs(incoming / item))
            else:
                shutil.copy2(fs(source), fs(incoming / item))
            kept.append(item)
    return kept


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("repo", help="GitHub repository as owner/name")
    parser.add_argument("--path", default=".", help="directory holding SKILL.md inside the repository (default: repository root)")
    parser.add_argument("--name", help="install directory name (default: the Skill directory's own name)")
    parser.add_argument("--ref", help="branch or tag to install (default: the default branch)")
    parser.add_argument("--from", dest="clone", type=Path, help="reuse an existing clone instead of downloading")
    parser.add_argument("--dest-root", type=Path, help="override the install directory (default: other-Skills/ next to this script)")
    parser.add_argument("--dry-run", action="store_true", help="download and report, but leave the install directory untouched")
    args = parser.parse_args()

    path = args.path.strip().strip("/").replace("\\", "/") or "."
    if not REPO_ID.match(args.repo) or ".." in path.split("/"):
        parser.error("repo must look like owner/name and --path must stay inside the repository")
    name = args.name or (args.repo.split("/")[1] if path == "." else path.rsplit("/", 1)[-1])
    if not NAME_ID.match(name):
        parser.error(f"unsafe install name: {name!r}")

    work = Path(tempfile.mkdtemp(prefix="skill-install-"))
    try:
        if args.clone:
            clone = args.clone.resolve()
            if not (clone / ".git").exists():
                raise RuntimeError(f"{clone} is not a git clone")
        else:
            clone = work / "repo"
            download(args.repo, args.ref, path, clone)
        commit, date = git("log", "-1", "--format=%H%x09%cI", cwd=clone).strip().split("\t")
        dest_root = (args.dest_root or Path(__file__).resolve().parents[1] / "other-Skills").resolve()
        dest = dest_root / name
        staging = work / "preview" if args.dry_run else dest_root / f".staging-{name}"
        if staging.exists():
            shutil.rmtree(fs(staging), ignore_errors=True)

        try:
            files, size, notes = write_blobs(clone, path, staging)
            if not (staging / "SKILL.md").is_file():
                raise RuntimeError(f"{path or '.'} in {args.repo} does not directly contain SKILL.md; pass --path")
            print(f"name        {name}")
            print(f"source      https://github.com/{args.repo}" + ("" if path == "." else f" ({path})"))
            print(f"commit      {commit}  {date}")
            print(f"size        {files} files, {size / 1024:.0f} KB")
            for note in notes:
                print(f"note        {note}")
            if args.dry_run:
                print(f"dry-run     would replace {dest}")
                return 0

            if dest.is_symlink() or getattr(dest, "is_junction", bool)():
                raise RuntimeError(f"{dest} is a link; refuse to replace it")
            dest_root.mkdir(parents=True, exist_ok=True)
            previous = None
            if dest.exists():
                previous = dest_root / f".previous-{name}"
                if previous.exists():
                    shutil.rmtree(fs(previous))
                dest.rename(previous)
            try:
                kept = carry_runtime_state(previous, staging) if previous else []
                staging.rename(dest)
            except BaseException:
                if previous is not None and not dest.exists():
                    previous.rename(dest)
                raise
            rebuilt = [item for item in BUILD_DEPENDENCIES if previous and (previous / item).exists()]
            if previous is not None:
                shutil.rmtree(fs(previous))
            if kept:
                print(f"kept        {', '.join(kept)} (local runtime state)")
            if rebuilt:
                print(f"re-run      the Skill's setup step: {', '.join(rebuilt)} was replaced")
            print(f"installed   {dest}")
            print(f"INSTALLED\t{name}\t{args.repo}\t{path}\t{commit}\t{date}\t{files}")
            return 0
        finally:
            if staging.exists():
                shutil.rmtree(fs(staging), ignore_errors=True)
    except RuntimeError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
