import json
import sys

REGISTRY_FILE = "registry.json"
STATE_FILE = "state.json"  # money spent today per agent; created automatically


def load_registry():
    with open(REGISTRY_FILE) as f:
        data = json.load(f)
    return {agent["id"]: agent for agent in data["agents"]}


def load_state():
    try:
        with open(STATE_FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def decide(agent_id, action, cost_eur):
    registry = load_registry()
    # R1: the agent must be in the registry
    if agent_id not in registry:
        return "DENY", "R1: agent not in registry"
    agent = registry[agent_id]
    # R2: the action must be inside the agent's allowed scope
    if action not in agent["allowed_actions"]:
        return "DENY", "R2: action outside the agent's scope"
    # R3: today's spending plus this request must stay within the daily budget
    state = load_state()
    spent = state.get(agent_id, 0)
    if spent + cost_eur > agent["daily_budget_eur"]:
        return "DENY", f"R3: budget exceeded ({spent} spent + {cost_eur} > {agent['daily_budget_eur']})"
    # R4: risk = autonomy x impact; 6 or more needs a human.
    # If the agent has a specific rating for this action, use it; otherwise use the agent's own.
    rating = agent.get("action_risk", {}).get(action, agent)
    risk = rating["autonomy"] * rating["impact"]
    if risk >= 6:
        return "NEEDS_HUMAN", f"R4: risk {risk} >= 6, a person must approve"
    state[agent_id] = spent + cost_eur
    save_state(state)
    return "ALLOW", "no rule blocked it (R1 to R4 passed)"


if __name__ == "__main__":
    agent_id, action, cost = sys.argv[1], sys.argv[2], float(sys.argv[3])
    decision, reason = decide(agent_id, action, cost)
    print(decision, "-", reason)
