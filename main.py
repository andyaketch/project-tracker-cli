import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils import storage, helpers


def add_user(args, users):
    if helpers.find_user(users, args.name):
        print("User already exists")
        return
    users.append(User(args.name, args.email))
    print("Added user:", args.name)


def list_users(args, users):
    helpers.show_users(users)


def add_project(args, users):
    user = helpers.find_user(users, args.user)
    if user is None:
        print("User not found")
        return
    if helpers.find_project(users, args.title):
        print("A project with that title already exists")
        return
    project = Project(args.title, args.description, args.due_date)
    user.add_project(project)
    print("Added project", args.title, "to", user.name)


def list_projects(args, users):
    if args.user:
        user = helpers.find_user(users, args.user)
        if user is None:
            print("User not found")
            return
        projects = user.projects
    else:
        projects = []
        for u in users:
            projects.extend(u.projects)
    helpers.show_projects(projects)


def search_projects(args, users):
    word = args.keyword.lower()
    found = []
    for u in users:
        for p in u.projects:
            if word in p.title.lower() or word in p.description.lower():
                found.append(p)
    helpers.show_projects(found)


def add_task(args, users):
    result = helpers.find_project(users, args.project)
    if result is None:
        print("Project not found")
        return
    owner, project = result
    assigned = args.assign if args.assign else owner.name
    if helpers.find_user(users, assigned) is None:
        print("Assigned user not found")
        return
    project.add_task(Task(args.title, assigned_to=assigned))
    print("Added task", args.title)


def list_tasks(args, users):
    result = helpers.find_project(users, args.project)
    if result is None:
        print("Project not found")
        return
    helpers.show_tasks(result[1].tasks)


def assign_task(args, users):
    result = helpers.find_project(users, args.project)
    if result is None:
        print("Project not found")
        return
    task = result[1].find_task(args.title)
    if task is None:
        print("Task not found")
        return
    if helpers.find_user(users, args.user) is None:
        print("User not found")
        return
    task.assigned_to = args.user
    print("Task assigned to", args.user)


def complete_task(args, users):
    result = helpers.find_project(users, args.project)
    if result is None:
        print("Project not found")
        return
    task = result[1].find_task(args.title)
    if task is None:
        print("Task not found")
        return
    task.complete()
    print("Task completed:", task.title)


def build_parser():
    parser = argparse.ArgumentParser(description="Project tracker CLI")
    sub = parser.add_subparsers(dest="command")

    p = sub.add_parser("add-user", help="Add a new user")
    p.add_argument("--name", required=True)
    p.add_argument("--email", default="")

    sub.add_parser("list-users", help="List all users")

    p = sub.add_parser("add-project", help="Add a project to a user")
    p.add_argument("--user", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--description", default="")
    p.add_argument("--due-date", default="")

    p = sub.add_parser("list-projects", help="List projects (optionaly by user)")
    p.add_argument("--user")

    p = sub.add_parser("search-projects", help="Search projects by keyword")
    p.add_argument("--keyword", required=True)

    p = sub.add_parser("add-task", help="Add a task to a project")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--assign", help="User name, default is project owner")

    p = sub.add_parser("list-tasks", help="List tasks of a project")
    p.add_argument("--project", required=True)

    p = sub.add_parser("assign-task", help="Assign a task to a user")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--user", required=True)

    p = sub.add_parser("complete-task", help="Mark a task as done")
    p.add_argument("--project", required=True)
    p.add_argument("--title", required=True)

    return parser


COMMANDS = {
    "add-user": add_user,
    "list-users": list_users,
    "add-project": add_project,
    "list-projects": list_projects,
    "search-projects": search_projects,
    "add-task": add_task,
    "list-tasks": list_tasks,
    "assign-task": assign_task,
    "complete-task": complete_task,
}

# these commands change data so we save after them
CHANGING = ["add-user", "add-project", "add-task", "assign-task", "complete-task"]


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return

    users = storage.load_data()
    try:
        COMMANDS[args.command](args, users)
    except ValueError as e:
        print("Error:", e)
        return

    if args.command in CHANGING:
        storage.save_data(users)


if __name__ == "__main__":
    main()