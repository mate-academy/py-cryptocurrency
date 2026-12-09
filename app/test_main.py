from unittest.mock import MagicMock, patch
from app.main import cryptocurrency_action


@patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_sell(
        mock_get_exchange_rate: MagicMock) -> None:
    mock_get_exchange_rate.return_value = 0.94
    assert (cryptocurrency_action(1)
            == "Sell all your cryptocurrency")


@patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_buy(
        mock_get_exchange_rate: MagicMock) -> None:
    mock_get_exchange_rate.return_value = 1.06
    assert (cryptocurrency_action(1)
            == "Buy more cryptocurrency")


@patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_nothing_low_boundary(
        mock_get_exchange_rate: MagicMock) -> None:
    mock_get_exchange_rate.return_value = 0.95
    assert (cryptocurrency_action(1)
            == "Do nothing")


@patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_nothing_high_boundary(
        mock_get_exchange_rate: MagicMock) -> None:
    mock_get_exchange_rate.return_value = 1.05
    assert (cryptocurrency_action(1)
            == "Do nothing")


@patch("app.main.get_exchange_rate_prediction")
def test_cryptocurrency_nothing_middle(
        mock_get_exchange_rate: MagicMock) -> None:
    mock_get_exchange_rate.return_value = 1
    assert (cryptocurrency_action(1)
            == "Do nothing")
