from collections.abc import Sequence


def compress_numbers(numbers: Sequence[int | float]) -> list[int | float]:
    """Return a new list with the first value from each run of equal numbers.

    Equality follows Python's numeric comparison. NaN values form separate runs.
    """
    compressed: list[int | float] = []

    for number in numbers:
        if not compressed or number != compressed[-1]:
            compressed.append(number)

    return compressed
