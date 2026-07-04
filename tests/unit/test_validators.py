from app.validators import is_valid_kenyan_plate


def test_valid_plate():
    assert is_valid_kenyan_plate("KDA 123B") is True


def test_invalid_plate_no_space():
    assert is_valid_kenyan_plate("KDA123B") is False


def test_invalid_plate_empty():
    assert is_valid_kenyan_plate("") is False


def test_invalid_plate_wrong_format():
    assert is_valid_kenyan_plate("ABC-123") is False
