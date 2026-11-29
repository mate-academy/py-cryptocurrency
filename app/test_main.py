from collections.abc import Generator
from unittest import mock

import pytest

from app.main import cryptocurrency_action


@pytest.fixture
def mock_get_exchange_rate_prediction() -> Generator[mock.Mock, None, None]:
    with mock.patch("app.main.get_exchange_rate_prediction") as mocked:
        yield mocked


@pytest.mark.parametrize(
    "current_rate, predicted_rate, expected_result",
    [
        (100, 100, "Do nothing"),
        (100, 94, "Sell all your cryptocurrency"),
        (100, 106, "Buy more cryptocurrency"),
        (100, 95, "Do nothing"),
        (100, 105, "Do nothing"),
        (100, 96, "Do nothing"),
        (100, 104, "Do nothing"),
        (100, 94.99, "Sell all your cryptocurrency"),
        (100, 105.01, "Buy more cryptocurrency"),
        (200, 211, "Buy more cryptocurrency"),
        (200, 189, "Sell all your cryptocurrency"),
        (200, 205, "Do nothing"),
    ],
)
def test_cryptocurrency_action(
    mock_get_exchange_rate_prediction: mock.Mock,
    current_rate: int | float,
    predicted_rate: int | float,
    expected_result: str,
) -> None:
    mock_get_exchange_rate_prediction.return_value = predicted_rate

    assert cryptocurrency_action(current_rate) == expected_result
