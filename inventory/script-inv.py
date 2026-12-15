#!/usr/bin/python3

import json
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
inventory_path = os.path.join(script_dir, "inventory.json")

with open(inventory_path, "r", encoding="utf-8") as f:
    data = json.load(f)

print(json.dumps(data))
