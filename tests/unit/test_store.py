from app import store


def setup_function():
    # pytest convention: runs before every test function in this module
    store.clear_all()


def test_add_vehicle():
    vehicle = store.add_vehicle("KDA 123B", "Joseph")
    assert vehicle["plate"] == "KDA 123B"
    assert vehicle["owner"] == "Joseph"


def test_get_vehicle_found():
    store.add_vehicle("KDA 123B", "Joseph")
    result = store.get_vehicle("KDA 123B")
    assert result is not None
    assert result["owner"] == "Joseph"


def test_get_vehicle_not_found():
    result = store.get_vehicle("GHOST 999")
    assert result is None


def test_delete_vehicle():
    store.add_vehicle("KDA 123B", "Joseph")
    deleted = store.delete_vehicle("KDA 123B")
    assert deleted["plate"] == "KDA 123B"
    assert store.get_vehicle("KDA 123B") is None


def test_delete_vehicle_not_found():
    assert store.delete_vehicle("GHOST 999") is None
