from unittest import mock

from app import main


@mock.patch("app.main.get_exchange_rate_prediction")
def test_buy_more_cryptocurrency(mocked_func: mock.MagicMock) -> None:
    mocked_func.return_value = 106
    assert main.cryptocurrency_action(100) == "Buy more cryptocurrency"


@mock.patch("app.main.get_exchange_rate_prediction")
def test_sell_all_your_cryptocurrency(mocked_func: mock.MagicMock) -> None:
    mocked_func.return_value = 94
    assert main.cryptocurrency_action(100) == "Sell all your cryptocurrency"


@mock.patch("app.main.get_exchange_rate_prediction")
def test_do_nothing(mocked_func: mock.MagicMock) -> None:
    mocked_func.return_value = 105
    assert main.cryptocurrency_action(100) == "Do nothing"
    mocked_func.return_value = 95
    assert main.cryptocurrency_action(100) == "Do nothing"
