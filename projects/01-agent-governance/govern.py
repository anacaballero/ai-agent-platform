import json
import sys

REGISTRY_FILE = "registry.json"


def load_registry():
    with open(REGISTRY_FILE) as f:
        data = json.load(f)
    return {agent["id"]: agent for agent in data["agents"]}


def decide(agent_id, action, cost_eur):
    registry = load_registry()
    # R1: the agent must be in the registry
    if agent_id not in registry:
        return "DENY", "R1: agent not in registry"
    return "ALLOW", "no rule blocked it (only R1 exists so far)"


if __name__ == "__main__":
    agent_id, action, cost = sys.argv[1], sys.argv[2], float(sys.argv[3])
    decision, reason = decide(agent_id, action, cost)
    print(decision, "-", reason)
