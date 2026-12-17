import getpass
import json
import os
import socket
import sys

from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor

# Tracing: every span is printed to stderr (the screen), so the JSON result on stdout stays clean.
provider = TracerProvider()
provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter(out=sys.stderr)))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("contained-agent")


def choose_action(task):
    # A tiny "agent" with no real model: it picks an action from keywords in the task.
    with tracer.start_as_current_span("choose_action") as span:
        task = task.lower()
        if "report" in task:
            action = "write_report"
        elif "email" in task:
            action = "send_email"
        else:
            action = "read_data"
        span.set_attribute("agent.action", action)
        return action


def eat_memory(megabytes):
    # Test helper: really reserves this much memory, to see what a memory limit does.
    with tracer.start_as_current_span("eat_memory") as span:
        span.set_attribute("memory.requested_mb", megabytes)
        block = bytearray(megabytes * 1024 * 1024)
        for i in range(0, len(block), 4096):
            block[i] = 1  # touch every page so the memory is really used
        return len(block) // (1024 * 1024)


def check_network():
    # Try to open a connection to a public server by IP address (no DNS needed).
    with tracer.start_as_current_span("check_network") as span:
        try:
            socket.create_connection(("1.1.1.1", 443), timeout=3).close()
            outcome = "reachable"
        except OSError:
            outcome = "blocked"
        span.set_attribute("network.result", outcome)
        return outcome


def check_write():
    # Try to create a file in /tmp (a place a normal user can usually write to).
    with tracer.start_as_current_span("check_write") as span:
        try:
            with open("/tmp/probe.txt", "w") as f:
                f.write("hello")
            outcome = "writable"
        except OSError:
            outcome = "read-only"
        span.set_attribute("filesystem.result", outcome)
        return outcome


def run():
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


def main():
    # One trace per run: "agent_run" is the parent span; the steps above are its children.
    with tracer.start_as_current_span("agent_run"):
        run()


if __name__ == "__main__":
    main()
