import argparse
import json
import os
import sys
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List, Optional


@dataclass
class FileEntry:
    path: str
    size: int
    mtime: float

    def to_dict(self):
        d = asdict(self)
        d["mtime_iso"] = datetime.fromtimestamp(self.mtime).isoformat()
        return d


def scan_dir(root: str, ignore: Optional[List[str]] = None) -> List[FileEntry]:
    entries: List[FileEntry] = []
    for base, _dirs, files in os.walk(root):
        for name in files:
            rel = os.path.join(base, name)
            try:
                if ignore and any(pat in rel for pat in ignore):
                    continue
                st = os.stat(rel)
                entries.append(FileEntry(path=rel, size=st.st_size, mtime=st.st_mtime))
            except (FileNotFoundError, PermissionError):
                continue
    return entries


def largest(entries: List[FileEntry], limit: int) -> List[FileEntry]:
    return sorted(entries, key=lambda e: e.size, reverse=True)[:limit]


def oldest(entries: List[FileEntry], limit: int) -> List[FileEntry]:
    return sorted(entries, key=lambda e: e.mtime)[:limit]


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="List large/old files to clean")
    p.add_argument("path", nargs="?", default=".", help="target directory")
    p.add_argument("--mode", choices=["largest", "oldest"], default="largest")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--json", dest="as_json", action="store_true", help="print JSON report")
    p.add_argument("--ignore", action="append", default=[], help="substring pattern to ignore; repeatable")
    p.add_argument("--ignore-file", default=".filecleanerignore", help="path to ignore file")
    args = p.parse_args(argv)

    root = os.path.abspath(args.path)
    if not os.path.isdir(root):
        print(f"Not a directory: {root}", file=sys.stderr)
        return 2

    ignore = list(args.ignore)
    igp = os.path.join(root, args.ignore_file) if not os.path.isabs(args.ignore_file) else args.ignore_file
    try:
        if os.path.exists(igp):
            with open(igp, "r", encoding="utf-8") as fh:
                for line in fh:
                    s = line.strip()
                    if s and not s.startswith('#'):
                        ignore.append(s)
    except OSError:
        pass

    entries = scan_dir(root, ignore=ignore)
    sel = largest(entries, args.limit) if args.mode == "largest" else oldest(entries, args.limit)

    if args.as_json:
        print(json.dumps([e.to_dict() for e in sel], indent=2))
    else:
        try:
            from .report import format_table
            print(format_table(sel))
        except Exception:
            for e in sel:
                print(f"{e.size:>12}  {datetime.fromtimestamp(e.mtime).isoformat()}  {e.path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
