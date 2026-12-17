class Task:
    id_counter = 1
    STATUSES = ["todo", "done"]

    def __init__(self, title, status="todo", assigned_to="", task_id=None):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to
        if task_id is None:
            task_id = Task.id_counter
        if task_id >= Task.id_counter:
            Task.id_counter = task_id + 1
        self.id = task_id

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in Task.STATUSES:
            raise ValueError("Status must be todo or done")
        self._status = value

    def complete(self):
        self.status = "done"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["title"],
            data.get("status", "todo"),
            data.get("assigned_to", ""),
            data["id"],
        )

    def __str__(self):
        return f"[{self.status}] {self.title} -> {self.assigned_to}"

    def __repr__(self):
        return f"Task(title={self.title!r}, status={self.status!r})"