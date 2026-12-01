from unittest import mock

import pytest

from app import main


@pytest.mark.parametrize(
    "predicted_rate, expected_action",
    [
        (106, "Buy more cryptocurrency"),
        (105, "Do nothing"),
        (100, "Do nothing"),
        (95, "Do nothing"),
        (94, "Sell all your cryptocurrency"),
    ]
)
def test_cryptocurrency_action(
    predicted_rate: int,
    expected_action: str
) -> None:
    with mock.patch(
        "app.main.get_exchange_rate_prediction",
        return_value=predicted_rate
    ) as mocked_prediction:
        assert main.cryptocurrency_action(100) == expected_action

    mocked_prediction.assert_called_once_with(100)
