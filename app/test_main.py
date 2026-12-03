from unittest import mock

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "current_rate, prediction, expected",
    [
        (100, 110, "Buy more cryptocurrency"),
        (100, 90, "Sell all your cryptocurrency"),
        (100, 100, "Do nothing"),
    ],
)
def test_should_return_expected_action_for_clear_prediction(
    current_rate: float,
    prediction: float,
    expected: str,
) -> None:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        mocked.return_value = prediction

        assert cryptocurrency_action(current_rate) == expected


@pytest.mark.parametrize(
    "prediction, expected",
    [
        (105.01, "Buy more cryptocurrency"),
        (105, "Do nothing"),
        (104.99, "Do nothing"),
        (95.01, "Do nothing"),
        (95, "Do nothing"),
        (94.99, "Sell all your cryptocurrency"),
    ],
)
def test_should_use_strict_five_percent_boundaries(
    prediction: float,
    expected: str,
) -> None:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        mocked.return_value = prediction

        assert cryptocurrency_action(100) == expected


@pytest.mark.parametrize(
    "prediction, expected",
    [
        (0, "Sell all your cryptocurrency"),
        (1000000, "Buy more cryptocurrency"),
    ],
)
def test_should_handle_extreme_predictions(
    prediction: float,
    expected: str,
) -> None:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        mocked.return_value = prediction

        assert cryptocurrency_action(100) == expected


@pytest.mark.parametrize(
    "current_rate, prediction, expected",
    [
        (0.5, 0.6, "Buy more cryptocurrency"),
        (0.5, 0.4, "Sell all your cryptocurrency"),
        (10 ** 12, 2 * 10 ** 12, "Buy more cryptocurrency"),
        (10 ** 12, 10 ** 12 // 2, "Sell all your cryptocurrency"),
        (10 ** 12, 10 ** 12 + 1, "Do nothing"),
    ],
)
def test_should_work_with_small_and_very_large_rates(
    current_rate: float,
    prediction: float,
    expected: str,
) -> None:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        mocked.return_value = prediction

        assert cryptocurrency_action(current_rate) == expected


def test_should_pass_current_rate_to_prediction_function() -> None:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        mocked.return_value = 100

        cryptocurrency_action(100)

        mocked.assert_called_once_with(100)


def test_should_raise_zero_division_error_when_current_rate_is_zero() -> None:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        mocked.return_value = 10

        with pytest.raises(ZeroDivisionError):
            cryptocurrency_action(0)


def test_should_compare_ratios_when_current_rate_is_negative() -> None:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        mocked.return_value = -90

        assert cryptocurrency_action(-100) == "Sell all your cryptocurrency"


@pytest.mark.parametrize("current_rate", ["100", None, [100]])
def test_should_raise_type_error_when_current_rate_has_incorrect_type(
    current_rate: object,
) -> None:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        mocked.return_value = 105.0

        with pytest.raises(TypeError):
            cryptocurrency_action(current_rate)
