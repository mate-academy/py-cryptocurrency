from unittest import mock
import pytest
from typing import Union

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    ("current_rate", "predicted_rate", "expected"),
    [
        (100, 106, "Buy more cryptocurrency"),
        (100, 200, "Buy more cryptocurrency"),
        (100, 94, "Sell all your cryptocurrency"),
        (100, 50, "Sell all your cryptocurrency"),
        (100, 105, "Do nothing"),
        (100, 95, "Do nothing"),
        (200, 211, "Buy more cryptocurrency"),
        (200, 189, "Sell all your cryptocurrency"),
        (200, 210, "Do nothing"),
        (200, 190, "Do nothing")
    ]
)
@mock.patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_action(
        mock_prediction: mock.MagicMock,
        current_rate: Union[int, float],
        predicted_rate: Union[int, float],
        expected: str
) -> None:
    mock_prediction.return_value = predicted_rate
    assert cryptocurrency_action(current_rate) == expected
