# Project 2 · A minimal agent in a locked-down container (local, no cloud)

A learning exercise: run a tiny agent inside a Docker container with guard rails and tracing.
It is not Azure AI Foundry and it was not deployed anywhere. The "agent" has no model: it picks an action from keywords.

## What is here
| File | Role |
|---|---|
| `agent.py` | The toy agent. Optional probes: a number (use that many MB of memory), `net` (try the internet), `write` (try to create a file). Every step is a trace span |
| `Dockerfile` | python:3.12-slim, a normal user `agent` (not root), OpenTelemetry SDK 1.46.1 |
| `SPEC.md` | The plan and the steps |

## Guard rails (each one tested before/after)
| Guard rail | Docker option | Before | After |
|---|---|---|---|
| Unprivileged user | `USER agent` in the Dockerfile | `root` (outside it ran as my own user) | `agent` |
| Memory limit | `--memory 30m --memory-swap 30m` | 50 MB request works | process killed, exit code 137 |
| No network | `--network none` | `reachable` | `blocked` |
| Read-only disk | `--read-only` | `writable` | `read-only` |
| CPU limit | `--cpus 0.5` | set, effect not measured | |

All together:
```
docker build -t contained-agent .
docker run --rm --memory 100m --memory-swap 100m --cpus 0.5 --network none --read-only \
  contained-agent "write a report" 20 net write
```

## Tracing
One trace per run: `agent_run` is the parent span; `choose_action`, `eat_memory`, `check_network` and `check_write` are its children (they share the `trace_id`, and their `parent_id` is the `span_id` of `agent_run`). Spans are printed to stderr; the JSON result goes to stdout.
Example of keeping only the traces: `docker run --rm contained-agent "write a report" net write > /dev/null`

## Known limits
- No real model, no identity, no cloud: this only shows the container mechanics.
- Spans are printed, not sent to a collector or stored.
- The CPU limit is set but its effect was not measured.
- Network is cut completely (`none`); an allow-list of destinations is not implemented.
