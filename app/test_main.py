
import pytest
from unittest.mock import patch
from unittest.mock import MagicMock


@pytest.mark.parametrize(
    "current_rate, prediction_rate, expected",
    [
        (100, 106, "Buy more cryptocurrency"),
        (100, 105, "Do nothing"),
        (100, 103, "Do nothing"),
        (100, 100, "Do nothing"),
        (100, 95, "Do nothing"),
        (100, 94, "Sell all your cryptocurrency"),
    ],
)
@patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_action(
    mock_prediction: MagicMock,
    current_rate: int,
    prediction_rate: int,
    expected: str,
) -> None:
    mock_prediction.return_value = prediction_rate

    from app.main import cryptocurrency_action

    assert cryptocurrency_action(current_rate) == expected
