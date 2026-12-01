"""Run pytest without access to real research storage; supports spawn workers."""

import os
import sys
from pathlib import Path


def deny_real_storage(event, args):
    if event not in ("open", "os.listdir", "os.scandir") or not args:
        return
    if not isinstance(args[0], (str, bytes, os.PathLike)):
        return
    root = Path(__file__).resolve().parents[3]
    path = Path(os.fsdecode(args[0])).absolute()
    if any(path.is_relative_to(root / name) for name in ("private", "data", "results")):
        raise PermissionError("TEST_SUITE_REAL_RESEARCH_STORAGE_ACCESS_BLOCKED")


def main():
    sys.addaudithook(deny_real_storage)
    import pytest

    return pytest.main(sys.argv[1:] or ["-q"])


if __name__ == "__main__":
    raise SystemExit(main())
