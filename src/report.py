from typing import Iterable
from .cli import FileEntry


def human_size(n: int) -> str:
    units = ["B", "KB", "MB", "GB", "TB"]
    s = float(n)
    for u in units:
        if s < 1024 or u == units[-1]:
            return f"{s:.1f}{u}"
        s /= 1024


def format_table(entries: Iterable[FileEntry]) -> str:
    lines = ["SIZE       MTIME                PATH"]
    for e in entries:
        lines.append(f"{human_size(e.size):>8}  {e.mtime:>10.0f}  {e.path}")
    return "\n".join(lines)

