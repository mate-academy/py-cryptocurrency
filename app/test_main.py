from unittest.mock import patch

import pytest

from app.main import get_decision


@pytest.mark.parametrize(
    "prediction, expected",
    [
        (110, "Buy"),
        (106, "Buy"),
        (105, "Do nothing"),
        (100, "Do nothing"),
        (95, "Do nothing"),
        (94, "Sell"),
        (90, "Sell"),
    ],
)
def test_get_decision(prediction: int, expected: str) -> None:
    with patch(
        "app.main.get_exchange_rate_prediction",
        return_value=prediction,
    ) as mock_prediction:
        result = get_decision("BTC", 100)
    assert result == expected
    mock_prediction.assert_called_once_with("BTC")
