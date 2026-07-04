from unittest.mock import patch

from app.mpesa import initiate_stk_push


@patch("app.mpesa.requests.post")
def test_stk_push_success(mock_post):
    mock_post.return_value.json.return_value = {
        "ResponseCode": "0",
        "CustomerMessage": "Success",
    }

    result = initiate_stk_push("254712345678", 100, "fake_token")

    assert result["ResponseCode"] == "0"
    mock_post.assert_called_once()


@patch("app.mpesa.requests.post")
def test_stk_push_failure_response(mock_post):
    mock_post.return_value.json.return_value = {
        "ResponseCode": "1",
        "errorMessage": "Insufficient funds",
    }

    result = initiate_stk_push("254712345678", 100, "fake_token")

    assert result["ResponseCode"] == "1"
