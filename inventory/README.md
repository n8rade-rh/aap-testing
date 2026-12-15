Examples of inventory formats you can source from a project in Controller, and options that show up when doing so.

Contents:

- **INI** (`invA.ini`, `invB.ini`) — groups and hosts, plus `host_vars/`
- **YAML** (`yml-inventory.yml`) — hosts in multiple overlapping groups
- **Script** (`script-inv.py` + `inventory.json`) — shows the JSON shape Ansible expects from an inventory script
  - Inventory scripts are uncommon; prefer inventory plugins when you can
  - The script resolves `inventory.json` next to itself (safe regardless of CWD)
- **ServiceNow** (`snow-inventory.now.yml`) — inventory plugin stub; needs ServiceNow credentials/collections configured to actually work
