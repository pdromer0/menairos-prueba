"""The vowel counter (T-06 of milestone 2)."""

import unicodedata

_VOWELS = frozenset("aeiouáéíóúü")


def cuenta_vocales(texto: str) -> int:
    """Return how many vowels ``texto`` has.

    The vowels are a, e, i, o and u, with or without an acute accent, plus ü,
    in lower and upper case. Other marks (à, â, ñ, ǘ, İ…) do not count. The text
    is normalised to NFC first, so a decomposed "á" counts like a precomposed one.
    """
    normalised = unicodedata.normalize("NFC", texto)
    return sum(1 for char in normalised if char.lower() in _VOWELS)
