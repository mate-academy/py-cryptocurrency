from unittest.mock import patch

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "current_rate, prediction, expected",
    [
        (100, 110, "Buy more cryptocurrency"),
        (100, 106, "Buy more cryptocurrency"),
        (100, 105, "Do nothing"),
        (100, 100, "Do nothing"),
        (100, 95, "Do nothing"),
        (100, 94, "Sell all your cryptocurrency"),
        (100, 90, "Sell all your cryptocurrency"),
        (200, 211, "Buy more cryptocurrency"),
        (200, 189, "Sell all your cryptocurrency"),
    ],
)
def test_cryptocurrency_action(
    current_rate: int, prediction: int, expected: str
) -> None:
    with patch(
        "app.main.get_exchange_rate_prediction",
        return_value=prediction,
    ) as mock_prediction:
        result = cryptocurrency_action(current_rate)
    assert result == expected
    mock_prediction.assert_called_once_with(current_rate)
