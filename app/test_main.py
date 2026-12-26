from unittest.mock import Mock, patch

from app.main import get_exchange_rate_prediction


def test_prediction_when_rate_is_higher() -> None:
    response = Mock()
    response.json.return_value = {"USD": {"rate_float": 10500.0}}
    with patch("app.main.requests.get", return_value=response):
        result = get_exchange_rate_prediction(10000)
    assert result == "Buy more bitcoins!"


def test_prediction_when_rate_is_lower() -> None:
    response = Mock()
    response.json.return_value = {"USD": {"rate_float": 9500.0}}
    with patch("app.main.requests.get", return_value=response):
        result = get_exchange_rate_prediction(10000)
    assert result == "Do not buy bitcoins!"


def test_prediction_when_rate_is_equal() -> None:
    response = Mock()
    response.json.return_value = {"USD": {"rate_float": 10000.0}}
    with patch("app.main.requests.get", return_value=response):
        result = get_exchange_rate_prediction(10000)
    assert result == "Do not buy bitcoins!"
