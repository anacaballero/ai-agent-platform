import getpass
import json
import os
import socket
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


def check_network():
    # Try to open a connection to a public server by IP address (no DNS needed).
    try:
        socket.create_connection(("1.1.1.1", 443), timeout=3).close()
        return "reachable"
    except OSError:
        return "blocked"


def check_write():
    # Try to create a file in /tmp (a place a normal user can usually write to).
    try:
        with open("/tmp/probe.txt", "w") as f:
            f.write("hello")
        return "writable"
    except OSError:
        return "read-only"


def main():
    task = sys.argv[1] if len(sys.argv) > 1 else "read the data"
    result = {
        "task": task,
        "action": choose_action(task),
        "running_as_user": getpass.getuser(),
        "user_id": os.getuid(),
    }
    # Optional extra arguments (for the limits exercises):
    #   a number  -> use that many MB of memory
    #   "net"     -> try to reach the internet
    #   "write"   -> try to create a file
    for arg in sys.argv[2:]:
        if arg.isdigit():
            result["memory_used_mb"] = eat_memory(int(arg))
        elif arg == "net":
            result["network"] = check_network()
        elif arg == "write":
            result["filesystem"] = check_write()
    print(json.dumps(result))


if __name__ == "__main__":
    main()
