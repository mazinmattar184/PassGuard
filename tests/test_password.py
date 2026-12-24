import pytest
from passguard import analyze_password, generate_passphrase


def test_abc123_is_weak():
    assert analyze_password("abc123")["strength"] == "Weak"


def test_long_mixed_password_is_strong():
    result = analyze_password("R!ver-C0met#2026-Blue")
    assert result["strength"] == "Strong"
    assert all(item["passed"] for item in result["checks"])


def test_common_password_is_weak_even_if_rules_pass():
    assert analyze_password("Password1!")["strength"] == "Weak"


def test_empty_password_is_weak():
    result = analyze_password("")
    assert result["strength"] == "Weak"
    assert result["length"] == 0


def test_tips_are_returned_for_short_password():
    result = analyze_password("hello")
    assert any("12 characters" in tip for tip in result["tips"])


def test_entropy_is_zero_for_empty_password():
    assert analyze_password("")["estimated_entropy_bits"] == 0


@pytest.mark.parametrize("count", [3, 4, 6, 8])
def test_passphrase_word_count(count):
    phrase = generate_passphrase(count)
    assert len(phrase.split("-")) == count


@pytest.mark.parametrize("count", [0, 2, 9])
def test_invalid_passphrase_word_count(count):
    with pytest.raises(ValueError):
        generate_passphrase(count)
