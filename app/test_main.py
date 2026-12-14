# write your code here
from unittest import mock
from app.main import cryptocurrency_action


@mock.patch("app.main.get_exchange_rate_prediction")
def test_buy_cryptocurrency(
        mocked_exchange_rate_prediction: mock.Mock
) -> None:
    mocked_exchange_rate_prediction.return_value = 1.1
    assert (
        cryptocurrency_action(1) == "Buy more cryptocurrency"
    )


@mock.patch("app.main.get_exchange_rate_prediction")
def test_do_nothing_sup_boundary(
        mocked_exchange_rate_prediction: mock.Mock
) -> None:
    mocked_exchange_rate_prediction.return_value = 1.05
    assert (
        cryptocurrency_action(1) == "Do nothing"
    )


@mock.patch("app.main.get_exchange_rate_prediction")
def test_do_nothing_one(
        mocked_exchange_rate_prediction: mock.Mock
) -> None:
    mocked_exchange_rate_prediction.return_value = 1
    assert (
        cryptocurrency_action(1) == "Do nothing"
    )


@mock.patch("app.main.get_exchange_rate_prediction")
def test_do_nothing_inf_boundary(
        mocked_exchange_rate_prediction: mock.Mock
) -> None:
    mocked_exchange_rate_prediction.return_value = 0.95
    assert (
        cryptocurrency_action(1) == "Do nothing"
    )


@mock.patch("app.main.get_exchange_rate_prediction")
def test_sell_criptocurrency(
        mocked_exchange_rate_prediction: mock.Mock
) -> None:
    mocked_exchange_rate_prediction.return_value = 0.9
    assert (
        cryptocurrency_action(1) == "Sell all your cryptocurrency"
    )
