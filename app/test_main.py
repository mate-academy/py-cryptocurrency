import pytest
from app import main


@pytest.mark.parametrize(
    "current_rate, forecasted_rate, expected",
    [
        (96, 106, "Buy more cryptocurrency"),
        (104, 94, "Sell all your cryptocurrency"),
        (100, 100, "Do nothing"),
        (101, 105, "Do nothing"),
        (100, 95, "Do nothing"),
        (100, 105, "Do nothing")
    ]
)
def test_cryptocurrency_buy_sell_nothing(
        current_rate: int | float,
        forecasted_rate: int | float,
        expected: str,
        monkeypatch: pytest.MonkeyPatch
) -> None:

    def get_exchange_rate_prediction_mock(_: int | float) -> int | float:
        return forecasted_rate

    monkeypatch.setattr(
        main,
        "get_exchange_rate_prediction",
        get_exchange_rate_prediction_mock
    )
    assert main.cryptocurrency_action(current_rate) == expected
