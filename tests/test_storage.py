from models.user import User
from utils import storage


def test_save_and_load(tmp_path):
    path = str(tmp_path / "users.json")
    storage.save_data([User("Alex", "a@test.com")], path)
    users = storage.load_data(path)
    assert users[0].name == "Alex"


def test_missing_file(tmp_path):
    assert storage.load_data(str(tmp_path / "nope.json")) == []


def test_bad_json(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{ not json")
    assert storage.load_data(str(path)) == []