from unittest.mock import patch

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "prediction, expected",
    [
        (110, "Buy more cryptocurrency"),
        (106, "Buy more cryptocurrency"),
        (105, "Do nothing"),
        (100, "Do nothing"),
        (95, "Do nothing"),
        (94, "Sell all your cryptocurrency"),
        (90, "Sell all your cryptocurrency"),
    ],
)
def test_cryptocurrency_action(
    prediction: int, expected: str
) -> None:
    with patch(
        "app.main.get_exchange_rate_prediction",
        return_value=prediction,
    ) as mock_prediction:
        result = cryptocurrency_action(100)
    assert result == expected
    mock_prediction.assert_called_once_with()
