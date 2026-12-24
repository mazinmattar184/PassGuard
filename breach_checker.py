"""Have I Been Pwned range API integration using k-anonymity."""

from __future__ import annotations

import hashlib
import requests

HIBP_RANGE_URL = "https://api.pwnedpasswords.com/range/{}"


def check_password_breach(password: str, timeout: int = 8) -> dict:
    """Check a password without sending the full password or full SHA-1 hash.

    Only the first five characters of the SHA-1 hash are sent to HIBP.
    The remaining hash suffix is compared locally against the response.
    """
    if not isinstance(password, str) or not password:
        raise ValueError("A non-empty password is required")

    sha1_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = sha1_hash[:5], sha1_hash[5:]

    response = requests.get(
        HIBP_RANGE_URL.format(prefix),
        headers={"User-Agent": "PassGuard-Password-Safety-Checker"},
        timeout=timeout,
    )
    response.raise_for_status()

    for line in response.text.splitlines():
        if ":" not in line:
            continue
        candidate_suffix, count_text = line.split(":", 1)
        if candidate_suffix.upper() == suffix:
            return {
                "status": "found",
                "breach_count": int(count_text),
                "message": "This password appears in known breach data. Do not use it."
            }

    return {
        "status": "not_found",
        "breach_count": 0,
        "message": "No match was found in the HIBP Pwned Passwords dataset."
    }
