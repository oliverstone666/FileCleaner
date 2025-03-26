import os
import tempfile
from src.cli import scan_dir, largest, oldest, FileEntry


def test_scan_dir_basic(tmp_path):
    f1 = tmp_path / "a.txt"
    f2 = tmp_path / "b.bin"
    f1.write_text("hello")
    f2.write_bytes(b"x" * 100)
    entries = scan_dir(str(tmp_path))
    assert any(e.path.endswith("a.txt") for e in entries)
    assert any(e.size == 100 for e in entries)


def test_largest_oldest_ordering():
    e1 = FileEntry(path="a", size=1, mtime=10)
    e2 = FileEntry(path="b", size=5, mtime=20)
    e3 = FileEntry(path="c", size=3, mtime=30)
    assert [e.path for e in largest([e1, e2, e3], 2)] == ["b", "c"]
    assert [e.path for e in oldest([e1, e2, e3], 2)] == ["a", "b"]

