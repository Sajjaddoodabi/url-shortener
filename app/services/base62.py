"""Base62 encoding/decoding for generating short codes from sequential IDs."""

BASE62_CHARSET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
BASE = len(BASE62_CHARSET)


def encode(num: int) -> str:
    """
    Encode an integer to a Base62 string.

    Args:
        num: Non-negative integer to encode

    Returns:
        Base62 encoded string

    Examples:
        >>> encode(0)
        'a'
        >>> encode(61)
        '9'
        >>> encode(62)
        'ba'
    """
    if num == 0:
        return BASE62_CHARSET[0]

    result = []
    while num > 0:
        result.append(BASE62_CHARSET[num % BASE])
        num //= BASE

    return ''.join(reversed(result))


def decode(s: str) -> int:
    """
    Decode a Base62 string to an integer.

    Args:
        s: Base62 encoded string

    Returns:
        Decoded integer

    Examples:
        >>> decode('a')
        0
        >>> decode('9')
        61
        >>> decode('ba')
        62
    """
    num = 0
    for char in s:
        num = num * BASE + BASE62_CHARSET.index(char)
    return num
