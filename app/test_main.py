import pytest
from unittest import mock
from typing import Union

from app import main


@pytest.mark.parametrize("current_rate, prediction_rate, result", [
    (100, 94, "Sell all your cryptocurrency"),
    (100, 95, "Do nothing"),
    (100, 100, "Do nothing"),
    (100, 105, "Do nothing"),
    (100, 106, "Buy more cryptocurrency"),
])
@mock.patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_action(
    mock_prediction_rate: mock.MagicMock,
    current_rate: Union[int, float],
    prediction_rate: float,
    result: str,
) -> None:
    mock_prediction_rate.return_value = prediction_rate
    assert main.cryptocurrency_action(current_rate) == result
