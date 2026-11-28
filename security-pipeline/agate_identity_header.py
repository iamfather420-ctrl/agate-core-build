#!/usr/bin/env python3
"""AGATE 380-character company/node identity header.

This module defines an identity and integrity envelope. It does not encrypt
software or replace the SolveX Crystal Clear Box distribution controls.
The HMAC key must be provisioned per node and kept outside the repository.
"""
from __future__ import annotations

import hashlib
import hmac
import re
import secrets
import time
from typing import Mapping

HEADER_LENGTH = 380
PREFIX = "AGATE"
_VERSION = "1"
_COMPANY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 .,&'()_+-]{0,79}$")
_NODE_RE = re.compile(r"^NODE-[0-9]{2,6}$")
_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,39}$")
_HEX_64_RE = re.compile(r"^[0-9a-f]{64}$")


class HeaderError(ValueError):
    """Raised when an AGATE identity header is malformed or unauthenticated."""


def _validate_inputs(company: str, node_id: str, solution_id: str, key_id: str) -> None:
    if not isinstance(company, str) or not _COMPANY_RE.fullmatch(company):
        raise HeaderError("Company name must be 1-80 safe printable ASCII characters.")
    if not isinstance(node_id, str) or not _NODE_RE.fullmatch(node_id):
        raise HeaderError("Node ID must use NODE- followed by 2-6 digits.")
    if not isinstance(solution_id, str) or not _ID_RE.fullmatch(solution_id):
        raise HeaderError("Solution ID contains unsupported characters or is too long.")
    if not isinstance(key_id, str) or not _ID_RE.fullmatch(key_id):
        raise HeaderError("Key ID contains unsupported characters or is too long.")


def create_header(
    *, company: str, node_id: str, solution_id: str, key_id: str,
    key: bytes, timestamp: int | None = None, nonce: str | None = None,
) -> str:
    """Create a signed, exactly 380-character AGATE header.

    The company name and node identifier remain human-readable. HMAC-SHA-256
    authenticates the identity fields; it does not conceal them.
    """
    _validate_inputs(company, node_id, solution_id, key_id)
    if not isinstance(key, bytes) or len(key) < 32:
        raise HeaderError("HMAC key must contain at least 32 random bytes.")
    ts = int(time.time()) if timestamp is None else timestamp
    if not isinstance(ts, int) or ts < 0:
        raise HeaderError("Timestamp must be a non-negative integer.")
    nonce_value = secrets.token_hex(16) if nonce is None else nonce
    if not isinstance(nonce_value, str) or not re.fullmatch(r"[0-9a-f]{32}", nonce_value):
        raise HeaderError("Nonce must be 32 lowercase hexadecimal characters.")

    canonical = (
        f"AGATE|{_VERSION}|COMPANY={company}|NODE={node_id}|"
        f"SOLUTION={solution_id}|KEY={key_id}|TS={ts}|NONCE={nonce_value}"
    )
    mac = hmac.new(key, canonical.encode("ascii"), hashlib.sha256).hexdigest()
    signed = f"{canonical}|MAC={mac}"
    if len(signed) > HEADER_LENGTH:
        raise HeaderError(f"Identity fields require {len(signed)} characters; maximum is {HEADER_LENGTH}.")
    header = signed.ljust(HEADER_LENGTH, " ")
    assert len(header) == HEADER_LENGTH and header.startswith(PREFIX)
    return header


def verify_header(
    header: str, *, key_lookup: Mapping[str, bytes],
    expected_company: str | None = None, expected_node: str | None = None,
    max_age_seconds: int | None = None, now: int | None = None,
) -> dict[str, str | int]:
    """Verify exact length, AGATE prefix, HMAC, optional identity and freshness."""
    if not isinstance(header, str) or len(header) != HEADER_LENGTH:
        raise HeaderError("Header must be exactly 380 characters.")
    if not header.startswith(PREFIX) or not header.isascii():
        raise HeaderError("Header must be ASCII and begin with AGATE.")
    if header.rstrip(" ") != header.rstrip(" ").strip():
        raise HeaderError("Unexpected leading or internal whitespace.")
    fields = header.rstrip(" ").split("|")
    if len(fields) != 9 or fields[0] != PREFIX or fields[1] != _VERSION:
        raise HeaderError("Unsupported AGATE header structure.")

    parsed: dict[str, str] = {}
    for item in fields[2:]:
        if "=" not in item:
            raise HeaderError("Malformed header field.")
        name, value = item.split("=", 1)
        if name in parsed or not value:
            raise HeaderError("Duplicate or empty header field.")
        parsed[name] = value
    required = {"COMPANY", "NODE", "SOLUTION", "KEY", "TS", "NONCE", "MAC"}
    if set(parsed) != required:
        raise HeaderError("Header fields do not match the AGATE v1 specification.")

    company, node_id = parsed["COMPANY"], parsed["NODE"]
    solution_id, key_id = parsed["SOLUTION"], parsed["KEY"]
    _validate_inputs(company, node_id, solution_id, key_id)
    if not re.fullmatch(r"[0-9]+", parsed["TS"]):
        raise HeaderError("Invalid timestamp.")
    if not re.fullmatch(r"[0-9a-f]{32}", parsed["NONCE"]):
        raise HeaderError("Invalid nonce.")
    if not _HEX_64_RE.fullmatch(parsed["MAC"]):
        raise HeaderError("Invalid MAC encoding.")

    key = key_lookup.get(key_id)
    if not isinstance(key, bytes) or len(key) < 32:
        raise HeaderError("Unknown or invalid node key.")
    canonical = (
        f"AGATE|{_VERSION}|COMPANY={company}|NODE={node_id}|"
        f"SOLUTION={solution_id}|KEY={key_id}|TS={parsed['TS']}|NONCE={parsed['NONCE']}"
    )
    expected_mac = hmac.new(key, canonical.encode("ascii"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected_mac, parsed["MAC"]):
        raise HeaderError("AGATE identity authentication failed.")

    timestamp = int(parsed["TS"])
    if expected_company is not None and not hmac.compare_digest(company, expected_company):
        raise HeaderError("Company identity mismatch.")
    if expected_node is not None and not hmac.compare_digest(node_id, expected_node):
        raise HeaderError("Node identity mismatch.")
    if max_age_seconds is not None:
        if max_age_seconds < 0:
            raise HeaderError("max_age_seconds cannot be negative.")
        current = int(time.time()) if now is None else now
        if timestamp > current or current - timestamp > max_age_seconds:
            raise HeaderError("Header is expired or timestamp is in the future.")

    return {
        "company": company, "node_id": node_id, "solution_id": solution_id,
        "key_id": key_id, "timestamp": timestamp, "nonce": parsed["NONCE"],
    }
