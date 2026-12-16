import getpass
import json
import os
import sys


def choose_action(task):
    # A tiny "agent" with no real model: it picks an action from keywords in the task.
    task = task.lower()
    if "report" in task:
        return "write_report"
    if "email" in task:
        return "send_email"
    return "read_data"


def main():
    task = sys.argv[1] if len(sys.argv) > 1 else "read the data"
    result = {
        "task": task,
        "action": choose_action(task),
        "running_as_user": getpass.getuser(),
        "user_id": os.getuid(),
    }
    print(json.dumps(result))


if __name__ == "__main__":
    main()
