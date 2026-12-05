from unittest import mock
import pytest

from app.main import cryptocurrency_action


@pytest.mark.parametrize(
    "current_rate, predicted_rate, expected_action",
    [
        # More than 5% higher -> Buy
        (100, 105.01, "Buy more cryptocurrency"),
        (100, 120, "Buy more cryptocurrency"),
        # More than 5% lower -> Sell
        (100, 94.99, "Sell all your cryptocurrency"),
        (100, 80, "Sell all your cryptocurrency"),
        # Boundary conditions (exact 5% increase/decrease -> Do nothing)
        (100, 105, "Do nothing"),
        (100, 95, "Do nothing"),
        # Within 5% range -> Do nothing
        (100, 100, "Do nothing"),
        (100, 104.99, "Do nothing"),
        (100, 95.01, "Do nothing"),
    ],
)
def test_cryptocurrency_action(
    current_rate: float,
    predicted_rate: float,
    expected_action: str,
) -> None:
    with mock.patch(
        "app.main.get_exchange_rate_prediction",
        return_value=predicted_rate,
    ) as mock_prediction:
        result = cryptocurrency_action(current_rate)
        mock_prediction.assert_called_once_with(current_rate)
        assert result == expected_action
