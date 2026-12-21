import pytest

import app.main as main


@pytest.mark.parametrize(
    "prediction",
    [
        (0.95), (1), (1.05)
    ]
)
def test_do_nothing(
        monkeypatch: pytest.MonkeyPatch,
        prediction: float | int) -> None:
    monkeypatch.setattr(main,
                        "get_exchange_rate_prediction",
                        lambda exchange_rate: prediction)
    assert main.cryptocurrency_action(1) == "Do nothing"


def test_buy(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(main,
                        "get_exchange_rate_prediction",
                        lambda exchange_rate: 1.06)
    assert main.cryptocurrency_action(1) == "Buy more cryptocurrency"


def test_sell(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(main,
                        "get_exchange_rate_prediction",
                        lambda exchange_rate: 0.94)
    assert main.cryptocurrency_action(1) == "Sell all your cryptocurrency"
