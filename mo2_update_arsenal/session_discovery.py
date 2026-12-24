"""Credential-free hints for discovering an already-running local MO2 bridge.

Descriptors are not authority: the desktop must validate the loopback URL and
probe /api/health before using one. This module never scans ports or processes.
"""
from __future__ import annotations

import json
import logging
import os
import stat
import sys
import tempfile
import threading
from pathlib import Path
from urllib.parse import urlsplit

MAX_DESCRIPTOR_BYTES = 4096
LOG = logging.getLogger(__name__)


def default_session_directory() -> Path | None:
    if sys.platform != "win32":
        return None
    local = os.environ.get("LOCALAPPDATA", "").strip()
    return Path(local) / "Modhunter" / "mo2-sessions" if local else None


class SessionDiscovery:
    """Atomically publish one process/port descriptor and clean up only our file."""

    def __init__(self, directory: Path | None = None):
        self.directory = Path(directory) if directory is not None else default_session_directory()
        self._lock = threading.Lock()
        self._path: Path | None = None
        self._written: bytes | None = None

    def publish(self, endpoint: str, profile_id: str, profile_name: str) -> bool:
        if self.directory is None:
            return False
        temporary: Path | None = None
        with self._lock:
            try:
                url = urlsplit(endpoint)
                if (url.scheme != "http" or url.hostname != "127.0.0.1" or url.username
                        or url.password or url.path != "/" or url.query or url.fragment
                        or url.port is None or not 1024 <= url.port <= 65535):
                    raise ValueError("Discovery requires a strict IPv4 loopback endpoint")
                profile_id, profile_name = str(profile_id), str(profile_name)
                if len(profile_id) > 256 or len(profile_name) > 512:
                    raise ValueError("MO2 profile identity exceeds the discovery size bound")
                pid = os.getpid()
                document = {"app": "Modhunter", "protocol": 1, "endpoint": endpoint,
                            "profileId": profile_id, "profileName": profile_name, "pid": pid}
                encoded = json.dumps(document, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
                if len(encoded) > MAX_DESCRIPTOR_BYTES:
                    raise ValueError("MO2 discovery descriptor exceeds 4096 bytes")
                destination = self.directory / f"{pid}-{url.port}.json"
                if destination == self._path and encoded == self._written and destination.is_file():
                    return True  # Keep refreshes cheap, but recover a removed discovery hint.
                self.directory.mkdir(parents=True, exist_ok=True)
                with tempfile.NamedTemporaryFile(mode="wb", prefix=destination.name + ".tmp-",
                                                 dir=self.directory, delete=False) as output:
                    temporary = Path(output.name)
                    output.write(encoded)
                    output.flush()
                    os.fsync(output.fileno())
                os.replace(temporary, destination)
                temporary = None
                self._path, self._written = destination, encoded
                return True
            except (OSError, ValueError, TypeError) as exc:
                LOG.warning("Modhunter MO2 session discovery could not be written: %s", exc)
                return False
            finally:
                if temporary is not None:
                    try:
                        temporary.unlink(missing_ok=True)
                    except OSError as exc:
                        LOG.warning("Modhunter discovery temporary file could not be removed: %s", exc)

    def close(self) -> None:
        with self._lock:
            path, written = self._path, self._written
            self._path = self._written = None
            if path is None or written is None:
                return
            try:
                before = path.lstat()
                def regular(info):
                    return stat.S_ISREG(info.st_mode) and not (
                        getattr(info, "st_file_attributes", 0) & 0x400)
                if not regular(before) or before.st_size != len(written):
                    return
                # A replaced FIFO must not block MO2 shutdown before descriptor
                # validation. Do not follow a replaced symlink on POSIX.
                def opener(name, flags):
                    return os.open(name, flags | getattr(os, "O_NONBLOCK", 0)
                                   | getattr(os, "O_NOFOLLOW", 0))
                fields = ("st_dev", "st_ino", "st_size", "st_mtime_ns")
                def same(first, second, keys):
                    return all(getattr(first, key) == getattr(second, key) for key in keys)
                with open(path, "rb", opener=opener) as source:
                    opened = os.fstat(source.fileno())
                    if not regular(opened) or not same(before, opened, fields):
                        return
                    current = source.read(MAX_DESCRIPTOR_BYTES + 1)
                    observed = os.fstat(source.fileno())
                    if not regular(observed) or not same(opened, observed, (*fields, "st_ctime_ns")):
                        return
                after = path.lstat()
                if current == written and regular(after) and same(before, after, (*fields, "st_ctime_ns")):
                    path.unlink()
                # Another writer's replacement is deliberately left alone.
            except FileNotFoundError:
                pass
            except OSError as exc:
                LOG.warning("Modhunter MO2 session discovery could not be removed: %s", exc)
