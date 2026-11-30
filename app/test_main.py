from unittest import mock

import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "prediction_rate,expected_action",
    [
        (106, "Buy more cryptocurrency"),
        (105, "Do nothing"),
        (100, "Do nothing"),
        (95, "Do nothing"),
        (94, "Sell all your cryptocurrency"),
    ],
    ids=[
        "prediction more than 5% higher: buy more",
        "prediction exactly 5% higher: do nothing",
        "prediction equal to current rate: do nothing",
        "prediction exactly 5% lower: do nothing",
        "prediction more than 5% lower: sell all",
    ],
)
@mock.patch("app.main.get_exchange_rate_prediction")
def test_action_depends_on_predicted_rate_change(
        mocked_prediction: mock.MagicMock,
        prediction_rate: float,
        expected_action: str
) -> None:
    mocked_prediction.return_value = prediction_rate

    assert cryptocurrency_action(100) == expected_action
