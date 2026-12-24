import pytest

from app import main


@pytest.mark.parametrize(
    "current_rate,predicted_rate,expected",
    [
        (100, 106, "Buy more cryptocurrency"),
        (100, 120, "Buy more cryptocurrency"),
        (100, 105.01, "Buy more cryptocurrency"),
        (100, 94, "Sell all your cryptocurrency"),
        (100, 80, "Sell all your cryptocurrency"),
        (100, 94.99, "Sell all your cryptocurrency"),
        (100, 105, "Do nothing"),
        (100, 95, "Do nothing"),
        (100, 100, "Do nothing"),
        (100, 103, "Do nothing"),
        (100, 97, "Do nothing"),
    ],
)
def test_cryptocurrency_action(
    current_rate: float,
    predicted_rate: float,
    expected: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        main,
        "get_exchange_rate_prediction",
        lambda exchange_rate: predicted_rate,
    )

    assert main.cryptocurrency_action(current_rate) == expected
