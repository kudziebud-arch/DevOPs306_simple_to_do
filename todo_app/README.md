# To-Do App

A simple command-line to-do app in Python. Tasks are saved in a JSON file
(`~/.todo_app.json` by default), so they stay between runs.

## Requirements
- Python 3.8+ (no extra packages)

## Usage
```bash
python main.py add "Buy milk" -p high     # add a task (low/medium/high)
python main.py list                       # show all tasks
python main.py list --show pending        # only unfinished (or: done)
python main.py done 1                     # mark task 1 complete
python main.py edit 1 "Buy oat milk"      # rename a task
python main.py delete 1                   # delete a task
python main.py clear                      # remove all completed tasks
python main.py menu                       # interactive menu (also: run with no args)
python main.py --file mytasks.json list   # use a custom data file
```

## Layout
```
todo_app/
├── main.py          # command-line interface
├── todo/
│   ├── __init__.py
│   └── storage.py   # TodoList class (JSON storage)
└── README.md
```
