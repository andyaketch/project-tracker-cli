import main
from utils import storage


def setup_file(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "DATA_FILE", str(tmp_path / "test.json"))


def test_full_flow(tmp_path, monkeypatch, capsys):
    setup_file(tmp_path, monkeypatch)
    main.main(["add-user", "--name", "Alex", "--email", "alex@test.com"])
    main.main(["add-project", "--user", "Alex", "--title", "CLI Tool"])
    main.main(["add-task", "--project", "CLI Tool", "--title", "Implement add-task"])
    main.main(["complete-task", "--project", "CLI Tool", "--title", "Implement add-task"])

    users = storage.load_data()
    assert users[0].projects[0].tasks[0].status == "done"


def test_duplicate_user(tmp_path, monkeypatch, capsys):
    setup_file(tmp_path, monkeypatch)
    main.main(["add-user", "--name", "Alex"])
    main.main(["add-user", "--name", "Alex"])
    assert "already exists" in capsys.readouterr().out
    assert len(storage.load_data()) == 1


def test_project_for_missing_user(tmp_path, monkeypatch, capsys):
    setup_file(tmp_path, monkeypatch)
    main.main(["add-project", "--user", "Nobody", "--title", "X"])
    assert "User not found" in capsys.readouterr().out


def test_search(tmp_path, monkeypatch, capsys):
    setup_file(tmp_path, monkeypatch)
    main.main(["add-user", "--name", "Alex"])
    main.main(["add-project", "--user", "Alex", "--title", "Website"])
    capsys.readouterr()
    main.main(["search-projects", "--keyword", "web"])
    assert "Website" in capsys.readouterr().out