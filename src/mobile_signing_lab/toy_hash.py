"""Hash helpers for the demo signer.

These helpers intentionally use standard hashlib primitives and dummy behavior.
They are not compatible with any production signing scheme.
"""

from __future__ import annotations

import hashlib


def normalize_body(body: str | bytes | None) -> bytes:
    """Return request body data as bytes."""

    if body is None:
        return b""
    if isinstance(body, bytes):
        return body
    if isinstance(body, str):
        return body.encode("utf-8")
    raise TypeError("body must be str, bytes, or None")


def demo_stub(body: bytes) -> str:
    """Return a dummy body stub for demo headers."""

    return hashlib.sha256(body).hexdigest().upper()


def short_digest(data: bytes, size: int = 8) -> bytes:
    """Return the first `size` bytes of a SHA-256 digest."""

    if size < 1:
        raise ValueError("size must be positive")
    return hashlib.sha256(data).digest()[:size]
