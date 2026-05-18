"""Toy byte transforms used by the demo signer.

The functions in this file are deliberately simple and are only meant to make
the demo output look transformed. They are not copied from a real app.
"""

from __future__ import annotations

import hashlib


def rotate_left8(value: int, bits: int) -> int:
    """Rotate an integer within one byte."""

    value &= 0xFF
    bits %= 8
    return ((value << bits) | (value >> (8 - bits))) & 0xFF


def xor_stream(data: bytes, key: bytes) -> bytes:
    """XOR data with a repeated key."""

    if not key:
        raise ValueError("key must not be empty")
    return bytes(byte ^ key[index % len(key)] for index, byte in enumerate(data))


def nibble_swap(data: bytes) -> bytes:
    """Swap high and low nibbles in every byte."""

    return bytes(((byte & 0x0F) << 4) | ((byte & 0xF0) >> 4) for byte in data)


def toy_mix(data: bytes, key: bytes) -> bytes:
    """Apply a small deterministic toy transform."""

    if not key:
        raise ValueError("key must not be empty")

    seed = hashlib.sha256(key + len(data).to_bytes(4, "big")).digest()
    rotated = bytes(
        rotate_left8(byte ^ seed[index % len(seed)], (index % 7) + 1)
        for index, byte in enumerate(data)
    )
    return xor_stream(nibble_swap(rotated), key)
