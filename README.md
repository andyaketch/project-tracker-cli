# Project Tracker CLI

A simple command line tool to manage users, projects and tasks.
Data is saved in `data/data.json`.

## Setup

```
pip install -r requirements.txt
```
or with pipenv:
```
pipenv install --dev
pipenv shell
```

## Usage

```
python main.py add-user --name "Alex" --email "alex@test.com"
python main.py list-users
python main.py add-project --user "Alex" --title "CLI Tool" --description "A cli app" --due-date 2026-12-31
python main.py list-projects --user "Alex"
python main.py search-projects --keyword "cli"
python main.py add-task --project "CLI Tool" --title "Implement add-task"
python main.py assign-task --project "CLI Tool" --title "Implement add-task" --user "Alex"
python main.py list-tasks --project "CLI Tool"
python main.py complete-task --project "CLI Tool" --title "Implement add-task"
```

Use `python main.py --help` or `python main.py <command> --help` for help.

## Structure

- `main.py` - CLI entry point (argparse)
- `models/` - Person, User, Project, Task classes
- `utils/` - file storage and display helpers
- `data/` - JSON data file
- `tests/` - pytest tests

## Relationships

- User has many Projects
- Project has many Tasks
- Task is assigned to a user by name

## Tests

```
pytest
```