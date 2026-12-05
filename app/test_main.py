from unittest.mock import patch

import pytest

from app import main


@pytest.mark.parametrize(
    ("prediction", "expected_action"),
    [
        (94.99, "Sell all your cryptocurrency"),
        (95, "Do nothing"),
        (100, "Do nothing"),
        (105, "Do nothing"),
        (105.01, "Buy more cryptocurrency"),
    ],
)
def test_cryptocurrency_action(
    prediction: float, expected_action: str
) -> None:
    current_rate = 100
    with patch.object(
        main, "get_exchange_rate_prediction", return_value=prediction
    ) as predict_rate:
        assert main.cryptocurrency_action(current_rate) == expected_action

    predict_rate.assert_called_once_with(current_rate)
