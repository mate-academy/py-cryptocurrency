from unittest import mock

from app.main import cryptocurrency_action


@mock.patch("app.main.get_exchange_rate_prediction")
def test_different_not_that_big(
        mocked_get_exchange_rate_prediction: mock.MagicMock,
) -> None:
    mocked_get_exchange_rate_prediction.return_value = 1
    response = cryptocurrency_action(1)
    assert response == "Do nothing"


@mock.patch("app.main.get_exchange_rate_prediction")
def test_crypto_cost_small(
        mocked_get_exchange_rate_prediction: mock.MagicMock,
) -> None:
    mocked_get_exchange_rate_prediction.return_value = 2
    response = cryptocurrency_action(1)
    assert response == "Buy more cryptocurrency"


@mock.patch("app.main.get_exchange_rate_prediction")
def test_crypto_cost_big(
        mocked_get_exchange_rate_prediction: mock.MagicMock,
) -> None:
    mocked_get_exchange_rate_prediction.return_value = 0.5
    response = cryptocurrency_action(1)
    assert response == "Sell all your cryptocurrency"


@mock.patch("app.main.get_exchange_rate_prediction")
def test_different_is_105(
        mocked_get_exchange_rate_prediction: mock.MagicMock,
) -> None:
    mocked_get_exchange_rate_prediction.return_value = 1.05
    response = cryptocurrency_action(1)
    assert response == "Do nothing"


@mock.patch("app.main.get_exchange_rate_prediction")
def test_different_is_095(
        mocked_get_exchange_rate_prediction: mock.MagicMock,
) -> None:
    mocked_get_exchange_rate_prediction.return_value = 0.95
    response = cryptocurrency_action(1)
    assert response == "Do nothing"
