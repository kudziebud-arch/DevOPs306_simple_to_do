"""To-Do app.

Examples:
  python main.py add "Buy milk" -p high
  python main.py list
  python main.py list --show pending
  python main.py done 1
  python main.py edit 1 "Buy oat milk"
  python main.py delete 1
  python main.py clear
  python main.py menu          # interactive mode
"""
import argparse
import sys

from todo import TodoList

MARK = {True: "[x]", False: "[ ]"}


def show(tasks):
    if not tasks:
        print("No tasks found.")
        return
    for t in tasks:
        print(f"{t['id']:>3} {MARK[t['done']]} {t['title']}  "
              f"(priority: {t['priority']}, added: {t['created']})")


def interactive(todo):
    while True:
        print("\n1) Add  2) List  3) Done  4) Edit  5) Delete  6) Clear done  0) Exit")
        c = input("Choose: ").strip()
        try:
            if c == "1":
                title = input("Task: ").strip()
                pr = input("Priority (low/medium/high) [medium]: ").strip() or "medium"
                print("Added:", todo.add(title, pr)["title"])
            elif c == "2":
                show(todo.list())
            elif c == "3":
                print("Completed:", todo.complete(int(input("Task id: ")))["title"])
            elif c == "4":
                tid = int(input("Task id: "))
                print("Updated:", todo.edit(tid, input("New title: ").strip())["title"])
            elif c == "5":
                print("Deleted:", todo.delete(int(input("Task id: ")))["title"])
            elif c == "6":
                print(f"Removed {todo.clear_done()} completed task(s).")
            elif c == "0":
                break
            else:
                print("Invalid choice.")
        except ValueError as e:
            print("Error:", e)


def build_parser():
    p = argparse.ArgumentParser(description="Simple to-do app")
    p.add_argument("--file", help="Path to the JSON data file (default: ~/.todo_app.json)")
    sub = p.add_subparsers(dest="cmd")

    a = sub.add_parser("add", help="Add a task")
    a.add_argument("title")
    a.add_argument("-p", "--priority", choices=["low", "medium", "high"], default="medium")

    l = sub.add_parser("list", help="List tasks")
    l.add_argument("--show", choices=["all", "pending", "done"], default="all")

    d = sub.add_parser("done", help="Mark a task complete")
    d.add_argument("id", type=int)

    e = sub.add_parser("edit", help="Rename a task")
    e.add_argument("id", type=int)
    e.add_argument("title")

    x = sub.add_parser("delete", help="Delete a task")
    x.add_argument("id", type=int)

    sub.add_parser("clear", help="Remove all completed tasks")
    sub.add_parser("menu", help="Interactive menu")
    return p


def main():
    parser = build_parser()
    args = parser.parse_args()
    todo = TodoList(args.file) if args.file else TodoList()

    try:
        if args.cmd == "add":
            t = todo.add(args.title, args.priority)
            print(f"Added #{t['id']}: {t['title']}")
        elif args.cmd == "list":
            show(todo.list(args.show))
        elif args.cmd == "done":
            print("Completed:", todo.complete(args.id)["title"])
        elif args.cmd == "edit":
            print("Updated:", todo.edit(args.id, args.title)["title"])
        elif args.cmd == "delete":
            print("Deleted:", todo.delete(args.id)["title"])
        elif args.cmd == "clear":
            print(f"Removed {todo.clear_done()} completed task(s).")
        elif args.cmd == "menu" or args.cmd is None:
            interactive(todo)
    except ValueError as e:
        print("Error:", e)
        sys.exit(1)


if __name__ == "__main__":
    main()
