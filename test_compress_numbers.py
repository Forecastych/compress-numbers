from math import isnan

import pytest

from compress_numbers import compress_numbers


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        pytest.param([], [], id="empty"),
        pytest.param([7], [7], id="single-value"),
        pytest.param([9, 9, 9, 9], [9], id="one-run"),
        pytest.param([3, 1, 2], [3, 1, 2], id="distinct-values-keep-order"),
        pytest.param([1, 1, 2, 2, 3], [1, 2, 3], id="multiple-runs"),
        pytest.param([0, 0, 1, 1, 0], [0, 1, 0], id="zero-in-separate-runs"),
        pytest.param([2, 1, 2, 1], [2, 1, 2, 1], id="alternating-values"),
        pytest.param([-2.5, -2.5, 0, -3, -3], [-2.5, 0, -3], id="negative-and-fractional"),
        pytest.param([1, 2, 3, 3, 3], [1, 2, 3], id="duplicate-run-at-end"),
        pytest.param(
            [float("-inf"), float("-inf"), 0, float("inf"), float("inf")],
            [float("-inf"), 0, float("inf")],
            id="infinite-values",
        ),
    ],
)
def test_compresses_only_consecutive_duplicates(numbers, expected):
    assert compress_numbers(numbers) == expected


@pytest.mark.parametrize(
    "numbers",
    [
        pytest.param([], id="empty"),
        pytest.param([3, 1], id="already-compressed"),
        pytest.param([3, 3, 1], id="needs-compression"),
    ],
)
def test_returns_new_list_without_mutating_input(numbers):
    original = numbers.copy()

    result = compress_numbers(numbers)

    assert numbers == original
    assert result is not numbers


def test_keeps_first_representation_of_equal_numbers():
    result = compress_numbers([1.0, 1, 2, 2.0])

    assert result == [1.0, 2]
    assert [type(number) for number in result] == [float, int]


def test_nan_values_form_separate_runs():
    nan = float("nan")

    result = compress_numbers([nan, nan])

    assert len(result) == 2
    assert all(isnan(number) for number in result)


def test_compresses_long_run_between_distinct_values():
    numbers = [1] + [0] * 10_000 + [2]

    assert compress_numbers(numbers) == [1, 0, 2]
