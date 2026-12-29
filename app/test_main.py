from unittest import mock

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "current_rate,prediction,expected",
    [
        (100, 106, "Buy more cryptocurrency"),
        (100, 200, "Buy more cryptocurrency"),
        (2, 2.2, "Buy more cryptocurrency"),
        (100, 105, "Do nothing"),
        (100, 100, "Do nothing"),
        (100, 95, "Do nothing"),
        (100, 94, "Sell all your cryptocurrency"),
        (100, 0, "Sell all your cryptocurrency"),
        (50, 40, "Sell all your cryptocurrency"),
    ],
)
def test_cryptocurrency_action(
    current_rate: float,
    prediction: float,
    expected: str,
) -> None:
    with mock.patch(
        "app.main.get_exchange_rate_prediction",
        return_value=prediction,
    ) as mocked_prediction:
        assert cryptocurrency_action(current_rate) == expected
        mocked_prediction.assert_called_once_with(current_rate)
