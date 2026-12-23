from unittest.mock import patch
import pytest
from app import main


@pytest.mark.parametrize(
    "current_rate, predicted_rate, expected",
    [
        (100, 110, "Buy more cryptocurrency"),
        (100, 106, "Buy more cryptocurrency"),
        (100, 105, "Do nothing"),
        (100, 104, "Do nothing"),
        (100, 100, "Do nothing"),
        (100, 96, "Do nothing"),
        (100, 95, "Do nothing"),
        (100, 94, "Sell all your cryptocurrency"),
        (100, 90, "Sell all your cryptocurrency"),
        (114, 123.2, "Buy more cryptocurrency"),
        (200, 212, "Buy more cryptocurrency"),
        (200, 188, "Sell all your cryptocurrency"),
        (200, 206, "Do nothing"),
        (10, 10.6, "Buy more cryptocurrency"),
        (10, 9.4, "Sell all your cryptocurrency")
    ],
    ids=["case_1_buy",
         "case_2_buy",
         "case_3_nothing",
         "case_4_nothing",
         "case_5_nothing",
         "case_6_nothing",
         "case_7_nothing",
         "case_8_sell",
         "case_9_sell",
         "case_10_buy",
         "case_11_buy",
         "case_12_sell",
         "case_13_nothing",
         "case_14_buy",
         "case_15_sell",
         ]
)
def test_return_crypto_action(current_rate: int | float,
                              predicted_rate: int | float,
                              expected: str
                              ) -> None:
    with patch(
            "app.main.get_exchange_rate_prediction"
    ) as mock_exchange_rate:
        mock_exchange_rate.return_value = predicted_rate
        assert main.cryptocurrency_action(current_rate) == expected
        mock_exchange_rate.assert_called_once_with(current_rate)
