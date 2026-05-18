"""Safe toy signer for educational examples."""

from __future__ import annotations

import base64
import hashlib
import json
import time
from urllib.parse import parse_qsl, urlsplit

from .toy_hash import demo_stub, normalize_body, short_digest
from .toy_transform import toy_mix, xor_stream

ARGUS_KEY = b"demo-argus-key"
GORGON_KEY = b"demo-gorgon-key"
LADON_KEY = b"demo-ladon-key"


def _canonical_url_parts(url: str) -> dict[str, object]:
    parsed = urlsplit(url)
    query_pairs = sorted(parse_qsl(parsed.query, keep_blank_values=True))
    return {
        "scheme": parsed.scheme,
        "host": parsed.netloc,
        "path": parsed.path or "/",
        "query": query_pairs,
    }


def _json_bytes(value: object) -> bytes:
    return json.dumps(value, separators=(",", ":"), sort_keys=True).encode("utf-8")


def _base64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")


def build_demo_headers(
    url: str,
    body: str | bytes | None = b"",
    timestamp: int | None = None,
) -> dict[str, str]:
    """Build deterministic dummy headers for a demo request.

    The output is useful for tests and documentation, but it cannot produce
    valid signatures for any third-party service.
    """

    if timestamp is None:
        timestamp = int(time.time())

    body_bytes = normalize_body(body)
    stub = demo_stub(body_bytes)
    canonical = {
        "request": _canonical_url_parts(url),
        "stub": stub,
        "timestamp": int(timestamp),
    }
    canonical_bytes = _json_bytes(canonical)

    argus_payload = b"demo-argus|" + canonical_bytes
    argus = _base64(toy_mix(argus_payload, ARGUS_KEY))

    gorgon_metadata = b"demo-gorgon|" + short_digest(canonical_bytes, 16)
    gorgon = toy_mix(gorgon_metadata, GORGON_KEY).hex()

    ladon_seed = hashlib.sha256(b"demo-ladon|" + canonical_bytes).digest()
    ladon_payload = xor_stream(ladon_seed[:16] + short_digest(body_bytes, 8), LADON_KEY)
    ladon = _base64(toy_mix(ladon_payload, LADON_KEY))

    return {
        "X-Demo-Argus": argus,
        "X-Demo-Gorgon": gorgon,
        "X-Demo-Khronos": str(int(timestamp)),
        "X-Demo-Ladon": ladon,
        "X-Demo-Stub": stub,
    }
