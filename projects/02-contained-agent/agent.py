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


def eat_memory(megabytes):
    # Test helper: really reserves this much memory, to see what a memory limit does.
    block = bytearray(megabytes * 1024 * 1024)
    for i in range(0, len(block), 4096):
        block[i] = 1  # touch every page so the memory is really used
    return len(block) // (1024 * 1024)


def main():
    task = sys.argv[1] if len(sys.argv) > 1 else "read the data"
    result = {
        "task": task,
        "action": choose_action(task),
        "running_as_user": getpass.getuser(),
        "user_id": os.getuid(),
    }
    # Optional second argument: how many MB of memory to use (for the limits exercise)
    if len(sys.argv) > 2:
        result["memory_used_mb"] = eat_memory(int(sys.argv[2]))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
