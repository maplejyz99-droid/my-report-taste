#!/usr/bin/env python3
"""Prepare a new NJU Beamer project from sources and pinned upstream assets."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'nju-sme-beamer'
MANIFEST = json.loads((ROOT / 'upstream-assets.json').read_text(encoding='utf-8'))
RAW_BASE = ('https://raw.githubusercontent.com/qby1210/nju_sme_beamer/'
            + MANIFEST['commit'] + '/')
MAX_ASSET_BYTES = 2 * 1024 * 1024


def asset_bytes(name: str, expected: str, upstream_dir: Path | None) -> bytes:
    if upstream_dir is None:
        with urlopen(RAW_BASE + name, timeout=30) as response:
            data = response.read(MAX_ASSET_BYTES + 1)
    else:
        with (upstream_dir / name).open('rb') as source:
            data = source.read(MAX_ASSET_BYTES + 1)
    if len(data) > MAX_ASSET_BYTES:
        raise ValueError(f'Upstream asset exceeds size limit: {name}')
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f'Upstream asset SHA-256 mismatch: {name}')
    return data


def cached_asset(name: str, expected: str, cache_dir: Path) -> bytes:
    # Recheck both the bound and the digest on every hit, including offline.
    try:
        return asset_bytes(expected, expected, cache_dir)
    except (FileNotFoundError, ValueError):
        pass
    data = asset_bytes(name, expected, None)
    cache_dir.mkdir(parents=True, exist_ok=True)
    # Concurrent project preparations must never observe a partial file.
    with tempfile.TemporaryDirectory(dir=cache_dir) as tmp:
        staged = Path(tmp) / 'asset'
        staged.write_bytes(data)
        staged.replace(cache_dir / expected)
    return data


def prepare(destination: Path, upstream_dir: Path | None = None,
            cache_dir: Path | None = None) -> Path:
    destination = destination.expanduser().absolute()
    if destination.exists() or destination.is_symlink():
        raise ValueError(f'Existing destination preserved: {destination}')
    if destination.resolve().is_relative_to(ROOT.parents[1].resolve()):
        raise ValueError('Choose a destination outside the installed skill.')
    source_files = [p for p in SOURCE.rglob('*') if p.is_file()]
    if any(p.is_symlink() for p in SOURCE.rglob('*')):
        raise ValueError('Unexpected symlink in bundled template.')
    # Download and verify before creating the user's project directory.
    if cache_dir is not None:
        if upstream_dir is not None:
            raise ValueError('Choose either an upstream directory or a download cache.')
        cache_dir = cache_dir.expanduser().resolve()
        if cache_dir.is_relative_to(destination.resolve()) or cache_dir.is_relative_to(ROOT.parents[1]):
            raise ValueError('Choose a cache outside the new project and installed skill.')
    assets = {name: cached_asset(name, sha, cache_dir) if cache_dir is not None
              else asset_bytes(name, sha, upstream_dir)
              for name, sha in MANIFEST['files'].items()}
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.nju-beamer-', dir=destination.parent) as tmp:
        stage = Path(tmp) / 'project'
        stage.mkdir()
        for source in source_files:
            target = stage / source.relative_to(SOURCE)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
        for name, data in assets.items():
            (stage / name).write_bytes(data)
        (stage / 'UPSTREAM-ASSETS.json').write_text(
            json.dumps(MANIFEST, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        # Reserve the final directory exclusively; never replace an existing project.
        destination.mkdir()
        try:
            shutil.copytree(stage, destination, dirs_exist_ok=True)
        except Exception:
            shutil.rmtree(destination)
            raise
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dest', type=Path, required=True, help='New project directory')
    source = parser.add_mutually_exclusive_group()
    source.add_argument('--upstream-dir', type=Path,
                        help='Use existing upstream assets instead of downloading; hashes still checked')
    source.add_argument('--cache-dir', type=Path,
                        help='Reuse verified downloads in this directory across projects')
    args = parser.parse_args()
    try:
        destination = prepare(args.dest, args.upstream_dir, args.cache_dir)
    except (OSError, ValueError) as exc:
        parser.exit(1, f'{exc}\n')
    print(f'Prepared: {destination}')
    print('In that directory, run: python3 build.py')
    print('Template code: MIT. School names and marks remain with their respective owners.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
