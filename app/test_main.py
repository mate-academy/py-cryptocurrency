from unittest import mock

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "predicted_rate,action",
    [
        pytest.param(
            106, "Buy more cryptocurrency",
            id="predicted rate is more than 5% higher"
        ),
        pytest.param(
            105, "Do nothing",
            id="predicted rate is exactly 5% higher"
        ),
        pytest.param(
            100, "Do nothing",
            id="predicted rate is the same"
        ),
        pytest.param(
            95, "Do nothing",
            id="predicted rate is exactly 5% lower"
        ),
        pytest.param(
            94, "Sell all your cryptocurrency",
            id="predicted rate is more than 5% lower"
        ),
    ]
)
@mock.patch("app.main.get_exchange_rate_prediction")
def test_action_depends_on_predicted_exchange_rate(
        mocked_get_exchange_rate_prediction: mock.MagicMock,
        predicted_rate: int,
        action: str
) -> None:
    mocked_get_exchange_rate_prediction.return_value = predicted_rate

    assert cryptocurrency_action(100) == action
