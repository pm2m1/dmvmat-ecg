"""Opaque CODE release transfer/checksums; no CSV fields or HDF payload access."""

import argparse
import concurrent.futures
import fcntl
import hashlib
import json
import os
import re
import stat
import subprocess
import threading
import zipfile
from pathlib import Path

from dmvmat_ecg.phase4.safety import new_json, sha

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "data/raw/code15_4916206"
_ACTIVE = set()
_ACTIVE_LOCK = threading.Lock()


class ResumeRejected(RuntimeError):
    """The response cannot safely be appended; preserve all partial bytes."""


class _TransientTransfer(RuntimeError):
    pass


def verify(path, entry):
    path = Path(path)
    if path.stat().st_size != entry["size"]:
        raise ValueError("Publisher byte count mismatch")
    algorithm, expected = entry["checksum"].split(":")
    if algorithm != "md5" or not re.fullmatch("[0-9a-f]{32}", expected):
        raise ValueError("Unexpected publisher checksum scheme")
    h = hashlib.md5()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * 1024**2), b""):
            h.update(block)
    if h.hexdigest() != expected:
        raise ValueError("Publisher MD5 mismatch; preserve artifact")


def extract(path, root):
    """Extract only the exact expected HDF5 member; no content is decoded."""
    expected = Path(path).stem + ".hdf5"
    destination = Path(root) / expected
    with zipfile.ZipFile(path) as archive:
        members = [v for v in archive.infolist() if not v.is_dir()]
        if len(members) != 1 or members[0].filename != expected:
            raise PermissionError("Unexpected archive members; no traversal or guessing")
        info = members[0]
        if destination.exists():
            if destination.stat().st_size != info.file_size:
                raise PermissionError("Partial extracted file preserved; no overwrite")
            return destination
        with archive.open(info) as source, destination.open("xb") as target:
            for block in iter(lambda: source.read(4 * 1024**2), b""):
                target.write(block)
            target.flush()
            os.fsync(target.fileno())
    return destination


def _headers(stream):
    """Consume redirect/informational headers before exposing any body bytes."""
    used = 0
    while True:
        line = stream.readline(65537)
        used += len(line)
        if not line:
            raise EOFError("No complete HTTP response")
        match = re.fullmatch(rb"HTTP/\S+\s+(\d{3})(?:\s+[^\r\n]*)?\r?\n", line)
        if not match or used > 65536:
            raise ResumeRejected("Invalid or oversized HTTP response headers")
        status, fields = int(match[1]), {}
        while True:
            line = stream.readline(65537)
            used += len(line)
            if not line:
                raise EOFError("Truncated HTTP response headers")
            if used > 65536:
                raise ResumeRejected("Oversized HTTP response headers")
            if line in (b"\r\n", b"\n"):
                break
            if b":" not in line:
                raise ResumeRejected("Malformed HTTP response header")
            key, val = line.split(b":", 1)
            fields.setdefault(key.strip().lower(), []).append(val.strip())
        if 100 <= status < 200 or status in (301, 302, 303, 307, 308):
            continue
        return status, fields


def _response_length(status, fields, offset, size):
    if status in (408, 429) or 500 <= status <= 599:
        raise _TransientTransfer(f"HTTP {status}")
    if offset and status == 200:
        raise ResumeRejected(
            f"Server ignored resume Range: HTTP 200, expected 206; {offset} bytes kept unchanged"
        )
    if status == 206:
        values = fields.get(b"content-range", [])
        match = re.fullmatch(rb"bytes (\d+)-(\d+)/(\d+)", values[0]) if len(values) == 1 else None
        if match is None:
            raise ResumeRejected("HTTP 206 requires one explicit Content-Range")
        start, end, total = map(int, match.groups())
        if start != offset or total != size or not start <= end < total:
            raise ResumeRejected("Content-Range differs from retained offset or publisher size")
        length = end - start + 1
    elif status == 200 and offset == 0:
        length = size  # A new empty file may receive a full response.
    else:
        raise ResumeRejected(f"Unexpected HTTP {status}; retained {offset} bytes unchanged")
    lengths = fields.get(b"content-length", [])
    if lengths and (len(lengths) != 1 or lengths[0] != str(length).encode()):
        raise ResumeRejected("Content-Length disagrees with the requested range")
    return length


def _stop(process):
    if process.poll() is None:
        try:
            process.terminate()
        except ProcessLookupError:
            pass
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=10)


def _identity(partial, fd):
    current, opened = partial.lstat(), os.fstat(fd)
    if (current.st_dev, current.st_ino) != (opened.st_dev, opened.st_ino):
        raise ResumeRejected("Partial file identity changed; no further writes")
    if not stat.S_ISREG(opened.st_mode) or opened.st_nlink != 1:
        raise ResumeRejected("Partial must be a single-link regular file")
    return opened.st_size


def _attempt(partial, fd, url, size, cancel):
    offset = _identity(partial, fd)
    command = [
        "curl",
        "--disable",  # First option: no .curlrc output/retry settings.
        "--fail",
        "--location",
        "--silent",
        "--show-error",
        "--suppress-connect-headers",
        "--include",
        "--retry",
        "0",
        "--connect-timeout",
        "30",
        "--speed-limit",
        "1024",
        "--speed-time",
        "300",
        "--proto",
        "=https",
        "--proto-redir",
        "=https",
        "--range",
        f"{offset}-",
        url,
    ]
    # Curl NEVER receives a partial filename or writable descriptor. Only this
    # parent writes it, using O_APPEND after validating this very GET's headers.
    with subprocess.Popen(command, stdout=subprocess.PIPE) as process:
        with _ACTIVE_LOCK:
            _ACTIVE.add((cancel, process))
        try:
            if cancel.is_set():
                raise InterruptedError("Download cancelled; partial preserved")
            try:
                status, fields = _headers(process.stdout)
            except EOFError:
                status, fields = None, {}
            expected = _response_length(status, fields, offset, size) if status is not None else 0
            if _identity(partial, fd) != offset:
                raise ResumeRejected("Partial size changed during HTTP handshake")
            received = 0
            if status is not None:
                while block := process.stdout.read(1024**2):
                    if cancel.is_set():
                        raise InterruptedError("Download cancelled; partial preserved")
                    if received + len(block) > expected:
                        raise ResumeRejected("Response body exceeds its validated range")
                    remaining = memoryview(block)
                    while remaining:
                        n = os.write(fd, remaining)
                        if n <= 0:
                            raise OSError("Partial append did not progress")
                        remaining = remaining[n:]
                    received += len(block)
            result = process.wait()
            kept = _identity(partial, fd)
            if kept != offset + received:
                raise ResumeRejected("Partial changed outside this append-only transfer")
            if kept == size:
                return  # Publisher MD5 still must pass before promotion.
            if result in (5, 6, 7, 16, 18, 28, 35, 52, 55, 56, 92):
                raise _TransientTransfer(f"curl {result}")
            if result:
                raise subprocess.CalledProcessError(result, command)
            if status is None or received != expected:
                raise _TransientTransfer("Incomplete HTTP response")
        finally:
            _stop(process)
            with _ACTIVE_LOCK:
                _ACTIVE.discard((cancel, process))
            os.fsync(fd)


def transfer(partial, url, size, *, cancel=None):
    """Unlimited external retries from actual retained size; never truncate."""
    partial = Path(partial)
    cancel = threading.Event() if cancel is None else cancel
    if not isinstance(size, int) or size <= 0:
        raise ValueError("Positive publisher byte count required")
    flags = os.O_WRONLY | os.O_CREAT | os.O_APPEND | os.O_NOFOLLOW
    fd = os.open(partial, flags, 0o600)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        retries = 0
        while True:
            kept = _identity(partial, fd)
            if kept > size:
                raise ResumeRejected("Partial exceeds publisher size; file preserved")
            if cancel.is_set():
                raise InterruptedError("Download cancelled; partial preserved")
            if kept == size:
                return
            try:
                _attempt(partial, fd, url, size, cancel)
            except _TransientTransfer as error:
                kept_now = _identity(partial, fd)
                if kept_now < kept:
                    raise ResumeRejected("Partial shrank outside this downloader") from error
                delay = min(600, 30 * 2 ** min(retries, 5))
                retries += 1
                print(
                    f"CODE_TRANSFER_RETRY file={partial.name} retry={retries} "
                    f"bytes_kept={kept_now} backoff_s={delay} reason={error}",
                    flush=True,
                )
                if cancel.wait(delay):
                    raise InterruptedError("Download cancelled; partial preserved") from error
    finally:
        os.close(fd)


def fetch(entry, cancel=None):
    name = entry["name"]
    if name != "exams.csv" and not re.fullmatch(r"exams_part(?:[0-9]|1[0-7])\.zip", name):
        raise PermissionError("Outside CODE file allowlist")
    url = f"https://zenodo.org/api/records/4916206/files/{name}/content"
    if entry["url"] != url:
        raise PermissionError("Unreviewed download URL")
    RAW.mkdir(parents=True, exist_ok=True)
    target, partial = RAW / name, RAW / (name + ".partial")
    receipt = RAW / (name + ".verified.json")
    if receipt.exists():
        old = json.loads(receipt.read_text())
        if (
            old.get("file") != name
            or old.get("bytes") != entry["size"]
            or old.get("publisher_md5") != entry["checksum"]
            or not target.exists()
            or target.stat().st_size != entry["size"]
            or old.get("local_sha256") != sha(target)
        ):
            raise PermissionError(
                "Previously verified artifact changed or is missing; preserve files"
            )
        print("CODE_ALREADY_VERIFIED_SKIPPED", name, flush=True)
    else:
        if not target.exists():
            transfer(partial, url, entry["size"], cancel=cancel)
            verify(partial, entry)
            if target.exists():
                raise FileExistsError("Destination appeared; no overwrite")
            os.rename(partial, target)
        else:
            verify(target, entry)
        new_json(
            receipt,
            dict(
                file=name,
                bytes=entry["size"],
                publisher_md5=entry["checksum"],
                local_sha256=sha(target),
                opaque_transfer_only=True,
            ),
        )
        print("CODE_PUBLISHER_CHECKSUM_VERIFIED", name, flush=True)
    if name.endswith(".zip"):
        result = extract(target, RAW)
        print("CODE_HDF5_EXTRACTED_OPAQUE", result.name, flush=True)
    return name


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--only", nargs="+")
    args = p.parse_args()
    os.umask(0o077)
    release = json.loads((ROOT / "docs/phase7/ZENODO_RELEASE.json").read_text())
    if release["record"] != 4916206 or release["licence"] != "cc-by-4.0":
        raise PermissionError("Release identity/licence differs")
    entries = {e["name"]: e for e in release["files"]}
    if set(entries) != {"exams.csv"} | {f"exams_part{i}.zip" for i in range(18)}:
        raise ValueError("Incomplete release metadata")
    selected = args.only or ["exams.csv", "exams_part17.zip"] + [
        f"exams_part{i}.zip" for i in range(17)
    ]
    if len(set(selected)) != len(selected) or not set(selected) <= set(entries):
        raise ValueError("Invalid download selection")
    cancel = threading.Event()
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(fetch, entries[k], cancel) for k in selected]
        try:
            for future in concurrent.futures.as_completed(futures):
                future.result()
        except BaseException:
            cancel.set()
            for future in futures:
                future.cancel()
            with _ACTIVE_LOCK:
                active = [p for event, p in _ACTIVE if event is cancel]
            for process in active:
                _stop(process)
            raise
    print("CODE_SELECTED_TRANSFERS_COMPLETE", len(selected), flush=True)


if __name__ == "__main__":
    main()
