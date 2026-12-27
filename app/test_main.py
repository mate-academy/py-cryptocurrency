from unittest.mock import patch

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "current_rate,predicted_rate,expected",
    [
        (100, 90, "Sell all your cryptocurrency"),
        (100, 94.99, "Sell all your cryptocurrency"),
        (100, 95, "Do nothing"),
        (100, 95.01, "Do nothing"),
        (100, 100, "Do nothing"),
        (100, 104.99, "Do nothing"),
        (100, 105, "Do nothing"),
        (100, 105.01, "Buy more cryptocurrency"),
        (100, 110, "Buy more cryptocurrency"),
        (200, 189, "Sell all your cryptocurrency"),
        (200, 190, "Do nothing"),
        (200, 210, "Do nothing"),
        (200, 211, "Buy more cryptocurrency"),
    ],
)
def test_cryptocurrency_action(
    current_rate: float,
    predicted_rate: float,
    expected: str,
) -> None:
    with patch(
        "app.main.get_exchange_rate_prediction",
        return_value=predicted_rate,
    ):
        assert cryptocurrency_action(current_rate) == expected
