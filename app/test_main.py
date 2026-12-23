from unittest.mock import patch

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "current,predicted,expected",
    [
        (100, 94.99, "Sell all your cryptocurrency"),
        (100, 95, "Do nothing"),
        (100, 95.01, "Do nothing"),
        (100, 100, "Do nothing"),
        (100, 104.99, "Do nothing"),
        (100, 105, "Do nothing"),
        (100, 105.01, "Buy more cryptocurrency"),
        (200, 209, "Do nothing"),
        (10, 9, "Sell all your cryptocurrency"),
    ],
)
def test_action_uses_strict_five_percent_thresholds(
    current: float, predicted: float, expected: str
) -> None:
    with patch("app.main.get_exchange_rate_prediction") as predict:
        predict.return_value = predicted
        assert cryptocurrency_action(current) == expected
        predict.assert_called_once_with(current)
