"""The sum of two integers (T-03 of milestone 2)."""


def suma(a: int, b: int) -> int:
    """Return ``a + b``.

    Raises TypeError when an argument is not an int; a bool is not accepted
    either, although it is a subclass of int.
    """
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("both arguments must be int, not bool")
    return a + b
