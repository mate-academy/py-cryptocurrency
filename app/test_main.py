import pytest
from unittest import mock

from typing import Any

from app.main import cryptocurrency_action


@mock.patch("app.main.get_exchange_rate_prediction")
@pytest.mark.parametrize(
    "current_rate, future_price, expected",
    (
        [567.0, 623.7, "Buy more cryptocurrency"],
        [265.0, 238.5, "Sell all your cryptocurrency"],
        [567.0, 567.6, "Do nothing"],
        [100, 105, "Do nothing"],
        [100, 95, "Do nothing"],
    ),
)
def test_cryptocurrency_action(
        mock_exchange: Any,
        current_rate: float,
        future_price: float,
        expected: str) -> None:
    mock_exchange.return_value = future_price
    assert cryptocurrency_action(current_rate) == expected
