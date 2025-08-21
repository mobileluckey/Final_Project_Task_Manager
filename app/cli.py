import argparse
import json
from datetime import datetime
from .db import init_db
from .models import create_task, list_tasks, mark_done, delete_task, summary

def valid_date(s):
    try:
        datetime.strptime(s, "%Y-%m-%d")
        return s
    except ValueError:
        raise argparse.ArgumentTypeError("Date must be YYYY-MM-DD")

def valid_priority(s):
    try:
        n = int(s)
    except ValueError:
        raise argparse.ArgumentTypeError("Priority must be an integer 1..5")
    if not (1 <= n <= 5):
        raise argparse.ArgumentTypeError("Priority must be between 1 and 5")
    return n

def main():
    parser = argparse.ArgumentParser(description="Task Manager CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init-db", help="Initialize the database")

    add_p = sub.add_parser("add", help="Add a new task")
    add_p.add_argument("title", help="Task title")
    add_p.add_argument("--due", type=valid_date, help="Due date YYYY-MM-DD")
    add_p.add_argument("--priority", type=valid_priority, default=3, help="1 (high) .. 5 (low), default=3")

    list_p = sub.add_parser("list", help="List tasks")
    list_p.add_argument("--status", choices=["open", "done"], help="Filter by status")

    done_p = sub.add_parser("done", help="Mark task done")
    done_p.add_argument("id", type=int, help="Task ID")

    del_p = sub.add_parser("del", help="Delete task")
    del_p.add_argument("id", type=int, help="Task ID")

    report_p = sub.add_parser("report", help="Summary report")
    report_p.add_argument("--json", action="store_true", help="Output JSON")

    args = parser.parse_args()

    if args.cmd == "init-db":
        init_db()
        print("Database initialized.")
    elif args.cmd == "add":
        task_id = create_task(args.title, args.due, args.priority)
        print(f"Created task #{task_id}: {args.title} (priority {args.priority})")
    elif args.cmd == "list":
        tasks = list_tasks(args.status)
        if not tasks:
            print("No tasks found.")
            return
        for t in tasks:
            print(f"[{t.id}] (p{t.priority}) {t.title} | due={t.due_date or '-'} | status={t.status}")
    elif args.cmd == "done":
        if mark_done(args.id):
            print(f"Task #{args.id} marked done.")
        else:
            print("No change (task may not exist or already done).")
    elif args.cmd == "del":
        if delete_task(args.id):
            print(f"Task #{args.id} deleted.")
        else:
            print("Task not found.")
    elif args.cmd == "report":
        s = summary()
        if args.json:
            print(json.dumps(s))
        else:
            print(f"Total: {s['total']} | Open: {s['open']} | Done: {s['done']}")

if __name__ == "__main__":
    main()
