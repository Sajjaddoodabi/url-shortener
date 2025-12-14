"""Tests for Base62 encoding/decoding."""

import pytest
from app.services.base62 import encode, decode


def test_encode_zero():
    """Test encoding 0 returns 'a'."""
    assert encode(0) == "a"


def test_encode_61():
    """Test encoding 61 returns '9'."""
    assert encode(61) == "9"


def test_encode_62():
    """Test encoding 62 returns 'ba'."""
    assert encode(62) == "ba"


def test_decode_a():
    """Test decoding 'a' returns 0."""
    assert decode("a") == 0


def test_decode_9():
    """Test decoding '9' returns 61."""
    assert decode("9") == 61


def test_decode_ba():
    """Test decoding 'ba' returns 62."""
    assert decode("ba") == 62


@pytest.mark.parametrize("num", [0, 1, 61, 62, 100, 1000, 10000, 916132832])
def test_encode_decode_roundtrip(num):
    """Test that encoding and then decoding returns the original number."""
    encoded = encode(num)
    decoded = decode(encoded)
    assert decoded == num


def test_encode_large_number():
    """Test encoding a large number."""
    # 916132832 should be a 5-character or less Base62 string
    result = encode(916132832)
    assert len(result) <= 5
    assert decode(result) == 916132832
