from rich.console import Console
from rich.table import Table

console = Console()


def find_user(users, name):
    for u in users:
        if u.name.lower() == name.lower():
            return u
    return None


def find_project(users, title):
    # returns the owner and the project
    for u in users:
        for p in u.projects:
            if p.title.lower() == title.lower():
                return u, p
    return None


def show_users(users):
    if not users:
        print("No users yet")
        return
    table = Table(title="Users")
    table.add_column("ID")
    table.add_column("Name")
    table.add_column("Email")
    table.add_column("Projects")
    for u in users:
        table.add_row(str(u.id), u.name, u.email, str(len(u.projects)))
    console.print(table)


def show_projects(projects):
    if not projects:
        print("No projects found")
        return
    table = Table(title="Projects")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Description")
    table.add_column("Due date")
    table.add_column("Tasks")
    for p in projects:
        table.add_row(str(p.id), p.title, p.description, p.due_date, str(len(p.tasks)))
    console.print(table)


def show_tasks(tasks):
    if not tasks:
        print("No tasks found")
        return
    table = Table(title="Tasks")
    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Status")
    table.add_column("Assigned to")
    for t in tasks:
        table.add_row(str(t.id), t.title, t.status, t.assigned_to)
    console.print(table)