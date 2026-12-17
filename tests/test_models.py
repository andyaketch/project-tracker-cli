import pytest
from models.user import User
from models.project import Project
from models.task import Task


def test_user_empty_name():
    with pytest.raises(ValueError):
        User("")


def test_user_bad_email():
    with pytest.raises(ValueError):
        User("Alex", "notanemail")


def test_user_add_project():
    user = User("Alex", "alex@test.com")
    user.add_project(Project("CLI Tool"))
    assert len(user.projects) == 1


def test_project_due_date_format():
    p = Project("Demo", due_date="Dec 5 2026")
    assert p.due_date == "2026-12-05"


def test_project_bad_date():
    with pytest.raises(ValueError):
        Project("Demo", due_date="not a date")


def test_task_complete():
    t = Task("Write code")
    assert t.status == "todo"
    t.complete()
    assert t.status == "done"


def test_task_bad_status():
    with pytest.raises(ValueError):
        Task("Write code", status="finished")


def test_find_task():
    p = Project("Demo")
    p.add_task(Task("Write code"))
    assert p.find_task("write code") is not None
    assert p.find_task("nothing") is None


def test_to_dict_and_back():
    user = User("Sam", "sam@test.com")
    project = Project("App", "an app", "2026-01-01")
    project.add_task(Task("Setup", assigned_to="Sam"))
    user.add_project(project)

    copy = User.from_dict(user.to_dict())
    assert copy.name == "Sam"
    assert copy.projects[0].title == "App"
    assert copy.projects[0].tasks[0].assigned_to == "Sam"