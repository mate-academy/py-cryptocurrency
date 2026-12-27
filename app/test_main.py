from unittest import mock

import pytest

from app import main


@pytest.mark.parametrize(
    "current_rate, predicted_rate, expected_action",
    [
        (100, 106.0, "Buy more cryptocurrency"),
        (100, 105.01, "Buy more cryptocurrency"),
        (100, 94.0, "Sell all your cryptocurrency"),
        (100, 94.99, "Sell all your cryptocurrency"),
        (100, 100.0, "Do nothing"),
        (100, 105.0, "Do nothing"),
        (100, 95.0, "Do nothing"),
    ],
)
@mock.patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_action(
    mock_prediction: mock.Mock,
    current_rate: int | float,
    predicted_rate: float,
    expected_action: str,
) -> None:
    mock_prediction.return_value = predicted_rate
    assert main.cryptocurrency_action(current_rate) == expected_action
