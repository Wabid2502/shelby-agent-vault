import json
import os

VAULT_FILE = "agents.json"

def load_vault():
    if not os.path.exists(VAULT_FILE):
        return {}

    with open(VAULT_FILE, "r") as f:
        return json.load(f)

def save_vault(data):
    with open(VAULT_FILE, "w") as f:
        json.dump(data, f, indent=4)

def store_agent(agent_name, data):
    vault = load_vault()
    vault[agent_name] = data
    save_vault(vault)

def get_agent(agent_name):
    vault = load_vault()
    return vault.get(agent_name, "agent not found")
