# Project 1 · Agent governance as code (local, no cloud)

A small learning exercise: rules for AI agents live in **code and data**, not in the model.
It is not a production system. The three agents are fictional.

## What is here
| File | Role |
|---|---|
| `registry.json` | Inventory of agents: owner, allowed actions, daily budget (EUR), autonomy and impact (1-3), optional per-action ratings (`action_risk`) |
| `govern.py` | Decides ALLOW / DENY / NEEDS_HUMAN for a request `agent action cost` |
| `state.json` | Created automatically. Money spent today per agent (not committed) |
| `audit.log.jsonl` | Created automatically. One JSON line per decision, append only (not committed) |
| `test_govern.py` | 7 unit tests, one per rule plus edge cases |

## Rules (first one that fires decides)
1. **R1** agent not in the registry -> DENY
2. **R2** action not in the agent's allowed actions -> DENY
3. **R3** spent today + this cost > daily budget -> DENY
4. **R4** risk = autonomy x impact >= 6 -> NEEDS_HUMAN (a person approves). Per-action rating wins over the agent's default
5. otherwise -> ALLOW, and the cost is added to the day's spending

The 1-3 scale and the threshold of 6 are my own convention for this exercise, not taken from a standard.

## Run it (from this folder)
```
python3 govern.py email-sender send_email 1
cat audit.log.jsonl
python3 -m unittest -v
```
Needs Python 3 only (standard library).

## Known limits
- No authentication or real identities; any caller can claim any agent id.
- Daily spend is a local file: not safe for several processes at once and it does not reset by itself each day.
- Risk is a fixed rating, not computed from context (for example, number of recipients).
- Approval for NEEDS_HUMAN is not implemented: the script only says a person is required.
