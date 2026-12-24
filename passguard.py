"""Core password analysis and secure passphrase generation for PassGuard."""

from __future__ import annotations

import math
import secrets
import string

# A small, transparent starter blocklist. Extend this list for a larger deployment.
COMMON_PASSWORDS = {
    "password", "password1", "password1!", "123456", "123456789", "12345678",
    "qwerty", "qwerty123", "abc123", "111111", "admin", "letmein",
    "welcome", "iloveyou", "000000", "passw0rd",
}

WORD_LIST = (
    "amber", "anchor", "apricot", "badger", "bamboo", "beacon", "birch",
    "bison", "blue", "breeze", "cactus", "candle", "canyon", "carpet",
    "cedar", "cello", "citrus", "cloud", "comet", "coral", "cricket",
    "daisy", "delta", "dolphin", "drizzle", "eagle", "ember", "falcon",
    "fern", "fjord", "forest", "galaxy", "garden", "ginger", "glacier",
    "harbor", "hazel", "heron", "honey", "indigo", "island", "jasmine",
    "jigsaw", "jupiter", "kernel", "lantern", "lemon", "lotus", "marble",
    "meadow", "meteor", "mint", "monarch", "nectar", "nova", "oasis",
    "ocean", "olive", "onyx", "orbit", "orchid", "otter", "panda",
    "pebble", "pepper", "phoenix", "piano", "planet", "pluto", "puzzle",
    "quartz", "rabbit", "raven", "river", "rocket", "saffron", "sailor",
    "saturn", "shadow", "silver", "solar", "sparrow", "spruce", "star",
    "summit", "thunder", "tiger", "timber", "topaz", "tulip", "velvet",
    "violet", "willow", "winter", "yonder", "zephyr",
)


def _estimate_entropy(password: str) -> float:
    """Rough character-pool entropy estimate; not a guarantee of crack time."""
    if not password:
        return 0.0
    pool = 0
    if any(c in string.ascii_lowercase for c in password):
        pool += 26
    if any(c in string.ascii_uppercase for c in password):
        pool += 26
    if any(c in string.digits for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)
    if any(not c.isascii() for c in password):
        pool += 100
    return round(len(password) * math.log2(max(pool, 1)), 1)


def analyze_password(password: str) -> dict:
    """Return a transparent rule-based assessment without retaining the input."""
    if not isinstance(password, str):
        raise TypeError("password must be a string")

    checks = [
        {"id": "length", "label": "At least 12 characters", "passed": len(password) >= 12},
        {"id": "lowercase", "label": "Contains a lowercase letter", "passed": any(c.islower() for c in password)},
        {"id": "uppercase", "label": "Contains an uppercase letter", "passed": any(c.isupper() for c in password)},
        {"id": "digit", "label": "Contains a number", "passed": any(c.isdigit() for c in password)},
        {"id": "symbol", "label": "Contains a symbol", "passed": any(not c.isalnum() and not c.isspace() for c in password)},
    ]

    tips = []
    if not password:
        tips.append("Enter a password to receive a security assessment.")
    else:
        if len(password) < 12:
            tips.append("Use at least 12 characters; longer is generally better.")
        if not any(c.islower() for c in password):
            tips.append("Add lowercase letters.")
        if not any(c.isupper() for c in password):
            tips.append("Add uppercase letters.")
        if not any(c.isdigit() for c in password):
            tips.append("Include at least one number.")
        if not any(not c.isalnum() and not c.isspace() for c in password):
            tips.append("Include a symbol, such as !, @, or #.")
        if password.lower() in COMMON_PASSWORDS:
            tips.append("Avoid common passwords and predictable patterns.")
        if password and len(set(password)) == 1:
            tips.append("Avoid repeating the same character.")

    score = sum(1 for item in checks if item["passed"])
    is_common = bool(password) and password.lower() in COMMON_PASSWORDS

    # Common-password detection overrides a superficially good character mix.
    if not password or is_common or len(password) < 8:
        strength = "Weak"
    elif score == 5 and len(password) >= 14:
        strength = "Strong"
    elif score >= 3 and len(password) >= 10:
        strength = "Medium"
    else:
        strength = "Weak"

    if password and not tips:
        tips.append("Good work. Prefer a unique password for every account and use a password manager.")

    return {
        "strength": strength,
        "score": score,
        "max_score": len(checks),
        "checks": checks,
        "tips": tips,
        "is_common": is_common,
        "length": len(password),
        "estimated_entropy_bits": _estimate_entropy(password),
    }


def generate_passphrase(words: int = 4) -> str:
    """Generate a passphrase with cryptographically secure random word selection."""
    if not 3 <= words <= 8:
        raise ValueError("words must be between 3 and 8")
    return "-".join(secrets.choice(WORD_LIST).strip() for _ in range(words))
