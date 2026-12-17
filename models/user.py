from models.person import Person
from models.project import Project


class User(Person):
    id_counter = 1

    def __init__(self, name, email="", user_id=None):
        super().__init__(name, email)
        if user_id is None:
            user_id = User.id_counter
        if user_id >= User.id_counter:
            User.id_counter = user_id + 1
        self.id = user_id
        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [p.to_dict() for p in self.projects],
        }

    @classmethod
    def from_dict(cls, data):
        user = cls(data["name"], data.get("email", ""), data["id"])
        for p in data.get("projects", []):
            user.add_project(Project.from_dict(p))
        return user

    def __str__(self):
        return f"{self.name} ({self.email}) - {len(self.projects)} projects"

    def __repr__(self):
        return f"User(name={self.name!r}, email={self.email!r})"