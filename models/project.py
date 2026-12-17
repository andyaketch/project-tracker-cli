from dateutil import parser as date_parser
from models.task import Task


class Project:
    id_counter = 1

    def __init__(self, title, description="", due_date="", project_id=None):
        self.title = title
        self.description = description
        self.due_date = due_date
        if project_id is None:
            project_id = Project.id_counter
        if project_id >= Project.id_counter:
            Project.id_counter = project_id + 1
        self.id = project_id
        self.tasks = []

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not value.strip():
            raise ValueError("Project title cant be empty")
        self._title = value.strip()

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        if not value:
            self._due_date = ""
            return
        try:
            self._due_date = date_parser.parse(value).strftime("%Y-%m-%d")
        except (ValueError, OverflowError):
            raise ValueError("Due date is not a valid date")

    def add_task(self, task):
        self.tasks.append(task)

    def find_task(self, title):
        for t in self.tasks:
            if t.title.lower() == title.lower():
                return t
        return None

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [t.to_dict() for t in self.tasks],
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(
            data["title"],
            data.get("description", ""),
            data.get("due_date", ""),
            data["id"],
        )
        for t in data.get("tasks", []):
            project.add_task(Task.from_dict(t))
        return project

    def __str__(self):
        return f"{self.title} (due {self.due_date or 'n/a'}) - {len(self.tasks)} tasks"

    def __repr__(self):
        return f"Project(title={self.title!r})"