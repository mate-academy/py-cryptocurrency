from typing import Union
from unittest import mock

import pytest

from app import main


@pytest.mark.parametrize(
    "current_rate,predicted_rate,expected_action",
    [
        pytest.param(
            100, 200, "Buy more cryptocurrency", id="much higher"
        ),
        pytest.param(
            100, 105.01, "Buy more cryptocurrency", id="just above +5%"
        ),
        pytest.param(100, 105, "Do nothing", id="exactly +5%"),
        pytest.param(100, 100, "Do nothing", id="rate is unchanged"),
        pytest.param(100, 95, "Do nothing", id="exactly -5%"),
        pytest.param(
            100, 94.99, "Sell all your cryptocurrency", id="just below -5%"
        ),
        pytest.param(
            100, 50, "Sell all your cryptocurrency", id="much lower"
        ),
    ],
)
def test_cryptocurrency_action(
    current_rate: Union[int, float],
    predicted_rate: Union[int, float],
    expected_action: str,
) -> None:
    with mock.patch(
        "app.main.get_exchange_rate_prediction",
        return_value=predicted_rate,
    ) as mocked_prediction:
        assert main.cryptocurrency_action(current_rate) == expected_action

    mocked_prediction.assert_called_once_with(current_rate)
