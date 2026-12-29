"""The greeting by hour of the day (T-01 of milestone 4)."""


def saludo_hora(hora: int) -> str:
    """Return the greeting for ``hora`` (0 to 23).

    6 to 13 gives "Buenos días.", 14 to 20 gives "Buenas tardes.". The night text
    (21 to 5) is not decided yet, so it raises NotImplementedError.

    Raises ValueError when ``hora`` is not an int from 0 to 23 (a bool is not valid).
    """
    if isinstance(hora, bool) or not isinstance(hora, int) or not 0 <= hora <= 23:
        raise ValueError("hora must be an integer from 0 to 23")
    if 6 <= hora <= 13:
        return "Buenos días."
    if 14 <= hora <= 20:
        return "Buenas tardes."
    raise NotImplementedError("the night greeting (21 to 5) is not decided yet")
