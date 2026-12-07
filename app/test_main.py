from unittest import mock
import pytest

from app import main


@pytest.mark.parametrize(
    "current_rate, prediction, expected",
    [
        (100, 106, "Buy more cryptocurrency"),
        (100, 94, "Sell all your cryptocurrency"),
        (100, 105, "Do nothing"),
        (100, 95, "Do nothing"),
        (100, 100, "Do nothing"),
        (100, 105.01, "Buy more cryptocurrency"),
        (100, 94.99, "Sell all your cryptocurrency"),
        (1000000, 1060000, "Buy more cryptocurrency"),
        (1000000, 940000, "Sell all your cryptocurrency")
    ],
)
def test_should_return_action_depending_on_predicted_rate_change(
        current_rate: int,
        prediction: float | int,
        expected: str) -> None:
    with mock.patch(
        "app.main.get_exchange_rate_prediction",
        return_value=prediction
    ):
        assert main.cryptocurrency_action(current_rate) == expected


def test_should_raise_zero_division_error_when_current_rate_is_zero() -> None:
    with mock.patch(
        "app.main.get_exchange_rate_prediction",
        return_value=100
    ):
        with pytest.raises(ZeroDivisionError):
            main.cryptocurrency_action(0)


def test_should_raise_type_error_when_current_rate_is_a_string() -> None:
    with mock.patch(
        "app.main.get_exchange_rate_prediction",
        return_value=250
    ):
        with pytest.raises(TypeError):
            main.cryptocurrency_action("193")
