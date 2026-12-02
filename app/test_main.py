from unittest.mock import patch, MagicMock
from app.main import cryptocurrency_action
import pytest


@patch("app.main.get_exchange_rate_prediction")
@pytest.mark.parametrize(
    "current_rate, predicted_rate, expected",
    [
        (100, 110, "Buy more cryptocurrency"),
        (100, 105, "Do nothing"),
        (100, 103, "Do nothing"),
        (100, 90, "Sell all your cryptocurrency"),
        (100, 95, "Do nothing"),
        (100, 97, "Do nothing"),

    ]
)
def test_cryptocurrency_action(
        mock_prediction: MagicMock,
        current_rate: int,
        predicted_rate: int,
        expected: str,
) -> None:
    mock_prediction.return_value = predicted_rate
    result = cryptocurrency_action(current_rate)
    assert result == expected
