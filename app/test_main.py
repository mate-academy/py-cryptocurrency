from unittest import mock

import pytest

from app import main


@pytest.mark.parametrize(
    "current_rate, predicted_rate",
    [
        (100, 105.01),
        (100, 106),
        (100, 150),
        (200, 210.5),
        (50, 52.6),
    ],
)
@mock.patch("app.main.get_exchange_rate_prediction")
def test_should_buy_when_predicted_rate_is_more_than_5_percent_higher(
        mocked_prediction: mock.MagicMock,
        current_rate: float,
        predicted_rate: float
) -> None:
    mocked_prediction.return_value = predicted_rate

    assert main.cryptocurrency_action(current_rate) == (
        "Buy more cryptocurrency"
    )


@pytest.mark.parametrize(
    "current_rate, predicted_rate",
    [
        (100, 94.99),
        (100, 94),
        (100, 50),
        (200, 189.5),
        (50, 47.4),
    ],
)
@mock.patch("app.main.get_exchange_rate_prediction")
def test_should_sell_when_predicted_rate_is_more_than_5_percent_lower(
        mocked_prediction: mock.MagicMock,
        current_rate: float,
        predicted_rate: float
) -> None:
    mocked_prediction.return_value = predicted_rate

    assert main.cryptocurrency_action(current_rate) == (
        "Sell all your cryptocurrency"
    )


@pytest.mark.parametrize(
    "current_rate, predicted_rate",
    [
        (100, 100),
        (100, 105),
        (100, 95),
        (100, 104),
        (100, 96),
        (200, 210),
        (200, 190),
    ],
)
@mock.patch("app.main.get_exchange_rate_prediction")
def test_should_do_nothing_when_difference_is_not_more_than_5_percent(
        mocked_prediction: mock.MagicMock,
        current_rate: float,
        predicted_rate: float
) -> None:
    mocked_prediction.return_value = predicted_rate

    assert main.cryptocurrency_action(current_rate) == "Do nothing"


@mock.patch("app.main.get_exchange_rate_prediction")
def test_should_request_prediction_for_current_rate(
        mocked_prediction: mock.MagicMock
) -> None:
    mocked_prediction.return_value = 100

    main.cryptocurrency_action(100)

    mocked_prediction.assert_called_once_with(100)
