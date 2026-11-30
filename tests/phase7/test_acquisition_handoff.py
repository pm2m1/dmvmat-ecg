"""A fully downloaded archive is not proof that its extracted HDF is complete."""

import hashlib
import io
import json
import os
import subprocess
import sys
import threading
import zipfile

import pytest

from dmvmat_ecg.phase7 import acquire
from dmvmat_ecg.phase7.run import extraction_ready


def test_extraction_writer_race_waits_for_complete_member_size(tmp_path):
    archive = tmp_path / "exams_part0.zip"
    hdf = tmp_path / "exams_part0.hdf5"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr(hdf.name, b"invented physical container bytes")
    (tmp_path / "exams_part0.zip.verified.json").write_text("{}")
    assert not extraction_ready(0, tmp_path)
    hdf.write_bytes(b"invented")
    assert not extraction_ready(0, tmp_path)
    hdf.write_bytes(b"invented physical container bytes")
    assert extraction_ready(0, tmp_path)
    hdf.write_bytes(b"invented physical container bytes EXTRA")
    with pytest.raises(PermissionError):
        extraction_ready(0, tmp_path)


class Cancel:
    def __init__(self, stop_after=None):
        self.delays = []
        self.stop_after = stop_after

    def is_set(self):
        return False

    def wait(self, delay):
        self.delays.append(delay)
        return self.stop_after is not None and len(self.delays) >= self.stop_after


class Process:
    def __init__(self, response, result=0, after_wait=None):
        self.stdout = io.BytesIO(response)
        self.result = result
        self.returncode = None
        self.terminated = False
        self.after_wait = after_wait

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.stdout.close()

    def poll(self):
        return self.returncode

    def wait(self, timeout=None):
        self.returncode = self.result
        if self.after_wait is not None:
            self.after_wait()
        return self.returncode

    def terminate(self):
        self.terminated = True
        self.result = -15

    def kill(self):
        self.result = -9


def response(start, total, body, *, status=206, end=None):
    end = total - 1 if end is None else end
    fields = (
        f"Content-Range: bytes {start}-{end}/{total}\r\nContent-Length: {end - start + 1}\r\n"
        if status == 206
        else f"Content-Length: {total}\r\n"
    )
    return f"HTTP/2 {status}\r\n{fields}\r\n".encode() + body


def requested_offset(command, partial):
    assert command[:2] == ["curl", "--disable"]
    assert command[command.index("--retry") + 1] == "0"
    assert command[command.index("--speed-limit") + 1] == "1024"
    assert command[command.index("--speed-time") + 1] == "300"
    assert "--output" not in command and str(partial) not in command
    return int(command[command.index("--range") + 1].removesuffix("-"))


@pytest.mark.parametrize("failure", [18, 28])
def test_failed_attempt_resumes_from_new_partial_size_and_never_shrinks(
    tmp_path, monkeypatch, capsys, failure
):
    p = tmp_path / "invented.partial"
    payload = bytes(range(64))
    p.write_bytes(payload[:8])
    inode = p.stat().st_ino
    offsets, sizes = [], []
    actual_open = os.open

    def append_only(path, flags, mode):
        assert flags & os.O_APPEND and not flags & os.O_TRUNC
        return actual_open(path, flags, mode)

    def popen(command, stdout):
        assert stdout == subprocess.PIPE
        offset = requested_offset(command, p)
        offsets.append(offset)
        assert p.read_bytes() == payload[:offset]
        body = payload[offset:12] if len(offsets) == 1 else payload[offset:]
        return Process(
            response(offset, len(payload), body),
            failure if len(offsets) == 1 else 0,
            lambda: sizes.append(p.stat().st_size),
        )

    monkeypatch.setattr(acquire.os, "open", append_only)
    monkeypatch.setattr(acquire.subprocess, "Popen", popen)
    cancel = Cancel()
    acquire.transfer(p, "https://example.invalid/invented", len(payload), cancel=cancel)
    assert offsets == [8, 12] and sizes == [12, 64]
    assert p.read_bytes() == payload and p.stat().st_ino == inode
    assert cancel.delays == [30]
    assert "bytes_kept=12" in capsys.readouterr().out


def test_resume_http200_is_fatal_before_any_body_is_appended(tmp_path, monkeypatch):
    p = tmp_path / "invented.partial"
    p.write_bytes(b"retained prefix")
    original = p.read_bytes()
    process = Process(response(0, 100, b"FULL RESTART BODY", status=200))
    monkeypatch.setattr(acquire.subprocess, "Popen", lambda *a, **k: process)
    cancel = Cancel()
    with pytest.raises(acquire.ResumeRejected, match="HTTP 200, expected 206"):
        acquire.transfer(p, "https://example.invalid/invented", 100, cancel=cancel)
    assert p.read_bytes() == original and process.terminated and cancel.delays == []


def test_206_with_wrong_start_rejected_without_writing(tmp_path, monkeypatch):
    p = tmp_path / "invented.partial"
    p.write_bytes(b"prefix")
    process = Process(response(0, 20, b"wrong body"))
    monkeypatch.setattr(acquire.subprocess, "Popen", lambda *a, **k: process)
    with pytest.raises(acquire.ResumeRejected, match="Content-Range differs"):
        acquire.transfer(p, "https://example.invalid/invented", 20, cancel=Cancel())
    assert p.read_bytes() == b"prefix"


def test_unlimited_retries_keep_bytes_backoff_caps_at_ten_minutes(tmp_path, monkeypatch):
    p = tmp_path / "invented.partial"
    p.write_bytes(b"prefix")
    offsets = []

    def popen(command, stdout):
        offsets.append(requested_offset(command, p))
        return Process(b"", 28)

    monkeypatch.setattr(acquire.subprocess, "Popen", popen)
    cancel = Cancel(stop_after=25)  # More than the removed20-attempt limit.
    with pytest.raises(InterruptedError):
        acquire.transfer(p, "https://example.invalid/invented", 100, cancel=cancel)
    assert offsets == [6] * 25 and p.read_bytes() == b"prefix"
    assert cancel.delays[:7] == [30, 60, 120, 240, 480, 600, 600]
    assert max(cancel.delays) == 600


def test_redirect_headers_never_enter_partial_and_range_chunks_continue(tmp_path, monkeypatch):
    p = tmp_path / "invented.partial"
    p.write_bytes(b"abc")
    payload = b"abcdefghij"
    offsets = []

    def popen(command, stdout):
        offset = requested_offset(command, p)
        offsets.append(offset)
        end = 5 if offset == 3 else 9
        prefix = b"HTTP/1.1 302 Found\r\nLocation: https://example.invalid/next\r\n\r\n"
        return Process(prefix + response(offset, 10, payload[offset : end + 1], end=end))

    monkeypatch.setattr(acquire.subprocess, "Popen", popen)
    cancel = Cancel()
    acquire.transfer(p, "https://example.invalid/invented", 10, cancel=cancel)
    assert offsets == [3, 6] and p.read_bytes() == payload and cancel.delays == []


def entry(name, payload):
    return dict(
        name=name,
        size=len(payload),
        checksum="md5:" + hashlib.md5(payload).hexdigest(),
        url=f"https://zenodo.org/api/records/4916206/files/{name}/content",
    )


def test_checksum_failure_preserves_partial_and_never_promotes(tmp_path, monkeypatch):
    monkeypatch.setattr(acquire, "RAW", tmp_path)
    item = entry("exams.csv", b"correct bytes")
    process = Process(response(0, item["size"], b"x" * item["size"]))
    monkeypatch.setattr(acquire.subprocess, "Popen", lambda *a, **k: process)
    with pytest.raises(ValueError, match="Publisher MD5 mismatch"):
        acquire.fetch(item)
    assert (tmp_path / "exams.csv.partial").read_bytes() == b"x" * item["size"]
    assert not (tmp_path / "exams.csv").exists()
    assert not (tmp_path / "exams.csv.verified.json").exists()


def test_verified_file_skips_transfer_and_md5(tmp_path, monkeypatch):
    monkeypatch.setattr(acquire, "RAW", tmp_path)
    payload = b"invented metadata, no clinical records\n"
    item = entry("exams.csv", payload)
    target = tmp_path / item["name"]
    target.write_bytes(payload)
    receipt = tmp_path / (item["name"] + ".verified.json")
    receipt.write_text(
        json.dumps(
            dict(
                file=item["name"],
                bytes=item["size"],
                publisher_md5=item["checksum"],
                local_sha256=hashlib.sha256(payload).hexdigest(),
            )
        )
    )
    before = receipt.read_bytes()

    def forbidden(*a, **k):
        raise AssertionError("Already verified file must not download or redo MD5")

    monkeypatch.setattr(acquire, "transfer", forbidden)
    monkeypatch.setattr(acquire, "verify", forbidden)
    assert acquire.fetch(item) == item["name"]
    assert receipt.read_bytes() == before and target.read_bytes() == payload
    assert not (tmp_path / "exams.csv.partial").exists()


def test_new_empty_file_allows_200_and_md5_verified_promotion(tmp_path, monkeypatch):
    monkeypatch.setattr(acquire, "RAW", tmp_path)
    payload = b"invented,metadata\n"
    item = entry("exams.csv", payload)
    commands = []

    def popen(command, stdout):
        commands.append(command)
        assert requested_offset(command, tmp_path / "exams.csv.partial") == 0
        return Process(response(0, len(payload), payload, status=200))

    monkeypatch.setattr(acquire.subprocess, "Popen", popen)
    assert acquire.fetch(item) == "exams.csv"
    assert (tmp_path / "exams.csv").read_bytes() == payload and len(commands) == 1
    receipt = json.loads((tmp_path / "exams.csv.verified.json").read_text())
    assert receipt["publisher_md5"] == item["checksum"]
    assert receipt["local_sha256"] == hashlib.sha256(payload).hexdigest()


def test_429_retries_without_writing_error_body(tmp_path, monkeypatch):
    p = tmp_path / "invented.partial"
    p.write_bytes(b"abc")
    offsets = []

    def popen(command, stdout):
        offsets.append(requested_offset(command, p))
        if len(offsets) == 1:
            return Process(b"HTTP/2 429\r\nContent-Length: 5\r\n\r\nERROR", 22)
        return Process(response(3, 6, b"def"))

    monkeypatch.setattr(acquire.subprocess, "Popen", popen)
    cancel = Cancel()
    acquire.transfer(p, "https://example.invalid/invented", 6, cancel=cancel)
    assert p.read_bytes() == b"abcdef" and offsets == [3, 3] and cancel.delays == [30]


def test_main_never_runs_more_than_two_transfers(tmp_path, monkeypatch):
    items = [
        entry(name, b"invented")
        for name in ("exams.csv", *(f"exams_part{i}.zip" for i in range(18)))
    ]
    folder = tmp_path / "docs/phase7"
    folder.mkdir(parents=True)
    (folder / "ZENODO_RELEASE.json").write_text(
        json.dumps(dict(record=4916206, licence="cc-by-4.0", files=items))
    )
    monkeypatch.setattr(acquire, "ROOT", tmp_path)
    monkeypatch.setattr(
        sys, "argv", ["acquire", "--only", "exams.csv", "exams_part0.zip", "exams_part1.zip"]
    )
    lock, gate = threading.Lock(), threading.Event()
    active, peak, completed = 0, 0, []

    def fetch(item, cancel):
        nonlocal active, peak
        with lock:
            active += 1
            peak = max(peak, active)
        gate.wait(0.1)
        with lock:
            active -= 1
            completed.append(item["name"])

    monkeypatch.setattr(acquire, "fetch", fetch)
    prior = os.umask(0o077)
    try:
        acquire.main()
    finally:
        os.umask(prior)
    assert len(completed) == 3 and peak == 2 and active == 0
