import pytest
from app import main


def test_cryptocurrency_action_with_random_incrase(
        monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        main, "get_exchange_rate_prediction", lambda exchange_rate: 200
    )
    result = main.cryptocurrency_action(100)
    assert result == "Buy more cryptocurrency"


def test_cryptocurrency_action_with_random_decrease(
        monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        main, "get_exchange_rate_prediction", lambda exchange_rate: 50
    )
    result = main.cryptocurrency_action(100)
    assert result == "Sell all your cryptocurrency"


def test_cryptocurrency_action_if_get_exchange_rate_prediction_result_1_05(
        monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        main, "get_exchange_rate_prediction", lambda exchange_rate: 105
    )
    result = main.cryptocurrency_action(100)
    assert result == "Do nothing"


def test_cryptocurrency_action_if_get_exchange_rate_prediction_result_0_95(
        monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(
        main, "get_exchange_rate_prediction", lambda exchange_rate: 95
    )
    result = main.cryptocurrency_action(100)
    assert result == "Do nothing"
