from unittest.mock import patch

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "current_rate, prediction_rate, expected",
    [
        (1, 1.05, "Do nothing"),
        (1, 0.95, "Do nothing"),
        (1, 1.06, "Buy more cryptocurrency"),
        (1, 0.94, "Sell all your cryptocurrency"),
    ]
)
def test_cryptocurrency_action(
        current_rate: float,
        prediction_rate: float,
        expected: str
) -> None:
    with (patch("app.main.get_exchange_rate_prediction") as mock):
        mock.return_value = prediction_rate

        assert cryptocurrency_action(current_rate) == expected
