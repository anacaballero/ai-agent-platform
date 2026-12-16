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
    agent = registry[agent_id]
    # R2: the action must be inside the agent's allowed scope
    if action not in agent["allowed_actions"]:
        return "DENY", "R2: action outside the agent's scope"
    return "ALLOW", "no rule blocked it (only R1 and R2 exist so far)"


if __name__ == "__main__":
    agent_id, action, cost = sys.argv[1], sys.argv[2], float(sys.argv[3])
    decision, reason = decide(agent_id, action, cost)
    print(decision, "-", reason)
