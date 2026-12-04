from typing import Any
from unittest.mock import Mock, patch

import pytest

from app.main import cryptocurrency_action

BUY = "Buy more cryptocurrency"
SELL = "Sell all your cryptocurrency"
NOTHING = "Do nothing"


@pytest.mark.parametrize(
    "current_rate, predicted_rate, expected",
    [
        (100, 106, BUY),
        (100, 105.01, BUY),
        (100, 105, NOTHING),
        (100, 100, NOTHING),
        (100, 95, NOTHING),
        (100, 94.99, SELL),
        (100, 94, SELL),
        (100, 200, BUY),
        (100, 1, SELL),
        (100, 0, SELL),
        (1000, 1051, BUY),
        (1000, 1050, NOTHING),
        (1000, 950, NOTHING),
        (1000, 949, SELL),
        (0.5, 0.6, BUY),
        (0.5, 0.5, NOTHING),
        (0.5, 0.4, SELL),
        (1000000, 2000000, BUY),
        (1000000, 1000000, NOTHING),
        (1000000, 500000, SELL),
        (1000000000000, 2000000000000, BUY),
    ],
)
@patch("app.main.get_exchange_rate_prediction")
def test_should_return_correct_action_for_predicted_rate(
    mocked_prediction: Mock,
    current_rate: float,
    predicted_rate: float,
    expected: str,
) -> None:
    mocked_prediction.return_value = predicted_rate

    assert cryptocurrency_action(current_rate) == expected


@pytest.mark.parametrize(
    "current_rate",
    [1, 100, 0.5, 1000000],
)
@patch("app.main.get_exchange_rate_prediction")
def test_should_ask_prediction_for_given_current_rate(
    mocked_prediction: Mock,
    current_rate: float,
) -> None:
    mocked_prediction.return_value = current_rate

    cryptocurrency_action(current_rate)

    mocked_prediction.assert_called_once_with(current_rate)


@pytest.mark.parametrize(
    "current_rate",
    [0, 0.0],
)
@patch("app.main.get_exchange_rate_prediction")
def test_should_raise_error_when_current_rate_is_zero(
    mocked_prediction: Mock,
    current_rate: float,
) -> None:
    mocked_prediction.return_value = 100

    with pytest.raises(ZeroDivisionError):
        cryptocurrency_action(current_rate)


@pytest.mark.parametrize(
    "current_rate",
    ["100", None, [100]],
)
@patch("app.main.get_exchange_rate_prediction")
def test_should_raise_error_for_incorrect_types(
    mocked_prediction: Mock,
    current_rate: Any,
) -> None:
    mocked_prediction.return_value = 100

    with pytest.raises(TypeError):
        cryptocurrency_action(current_rate)
