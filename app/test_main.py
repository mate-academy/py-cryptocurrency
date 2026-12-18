from unittest import mock

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "prediction_rate,expected_action",
    [
        (105.01, "Buy more cryptocurrency"),
        (105, "Do nothing"),
        (100, "Do nothing"),
        (95, "Do nothing"),
        (94.99, "Sell all your cryptocurrency"),
    ],
    ids=[
        "buy when prediction is more than 5% higher",
        "do nothing when prediction is exactly 5% higher",
        "do nothing when rate does not change",
        "do nothing when prediction is exactly 5% lower",
        "sell when prediction is more than 5% lower",
    ]
)
def test_cryptocurrency_action_depends_on_predicted_rate(
        prediction_rate: float,
        expected_action: str
) -> None:
    with mock.patch(
        "app.main.get_exchange_rate_prediction",
        return_value=prediction_rate
    ):
        assert cryptocurrency_action(100) == expected_action
