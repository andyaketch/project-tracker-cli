class Person:
    def __init__(self, name, email=""):
        self.name = name
        self.email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not value.strip():
            raise ValueError("Name cant be empty")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if value and "@" not in value:
            raise ValueError("Email is not valid")
        self._email = value