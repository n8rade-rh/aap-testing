# AAP Testing Project

Sample playbooks, rulebooks, and inventories for exercising Ansible Automation Platform (Controller, Hub, and Event-Driven Ansible) in a lab.

**Lab use only.** Do not point this at production AAP or reuse production credentials.

## Quick start

```bash
ansible-playbook setup.yml -e \
  "my_host=aap.example.com \
   my_username=admin \
   my_password=redhat"
```

Replace `my_host` with your AAP gateway/Controller hostname. Controller and EDA projects sync from `my_scm_url` (defaults to this repo). Override it if you fork:

```bash
-e my_scm_url=https://github.com/<you>/aap-testing.git
```

You will be prompted for `registry.redhat.io` credentials unless you pass them as extra vars (see below).

## Prerequisites

Install these collections and match (or confirm compatibility with) your AAP component versions before running `setup.yml`:

| Collection | Hub link |
| --- | --- |
| `ansible.platform` | [Automation Hub](https://console.redhat.com/ansible/automation-hub/collections/published/ansible/platform/details) |
| `ansible.controller` | [Automation Hub](https://console.redhat.com/ansible/automation-hub/collections/published/ansible/controller/details) |
| `ansible.hub` | [Automation Hub](https://console.redhat.com/ansible/automation-hub/collections/published/ansible/hub/details) |
| `ansible.eda` | [Automation Hub](https://console.redhat.com/ansible/automation-hub/collections/published/ansible/eda/details) |

`collections/requirements.yml` is an example Galaxy/Hub requirements file for project-sourced collection installs; it does **not** replace the platform collections above.

## `setup.yml` extra vars

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `my_host` | yes | — | AAP hostname (gateway or component URL host) |
| `my_scm_url` | no | `https://github.com/n8rade-rh/aap-testing.git` | Git URL used for Controller and EDA projects; override when forking |
| `my_username` / `my_password` | one auth method | — | AAP login (typical for labs) |
| `my_token` | one auth method | — | AAP API token; if omitted, one is created for EDA |
| `my_org` | no | `Default` | Organization **name** (not numeric ID) |
| `my_validate_certs` | no | `false` | TLS certificate validation |
| `rhregistry_username` / `rhregistry_password` | no | prompted | Credentials for `registry.redhat.io` (EE/DE pulls) |

## What `setup.yml` creates

**Controller**

- Project `Testing Repo` (from `my_scm_url`)
- Inventory `Testing Inventory` with host `localhost` in group `local`
- Job template `Test Template` → `test-playbook.yml`
- Workflow job template `Test Workflow Template` (success / failure / always branches)

**Automation Hub**

- Community remote requirements (`community.general`) and a non-blocking sync
- Remote registry for `registry.redhat.io` and a mirrored EE (`local-ee-minimal-rhel9`)

**Event-Driven Ansible**

- Controller token for launching jobs
- Project `Testing Repo`, container registry credential, decision environment `Basic DE`
- Rulebook activation `Test Rulebook Activation` → `rulebooks/test-rulebook.yml`

That activation launches the stock **Demo Job Template** (shipped with Controller), not `Test Template`. Keep Demo Job Template present, or change the rulebook / activation to match a template you own.

## Other playbooks

| Playbook | Purpose |
| --- | --- |
| `test-playbook.yml` | Job template smoke test; dumps environment on localhost |
| `pauser.yml` | Long pause so you can inspect a running job container |
| `updates.yaml` | Apply yum updates (`security_only`, default `true`) |
| `windoze-testing.yml` | Fetch `/etc/hosts` locally; commented Windows copy/install examples |

## Rulebooks (`rulebooks/`)

| Rulebook | Purpose |
| --- | --- |
| `test-rulebook.yml` | `ansible.eda.range` source; fires Demo Job Template once |
| `webhook.yml` | Webhook on `0.0.0.0:5050`; always runs Demo Job Template |
| `debug-secret.yml` | Exercises secret vs non-secret extra vars / credentials with a range source |

## Inventory samples (`inventory/`)

Examples for project-sourced inventories: INI, YAML, JSON + script, host_vars, and a ServiceNow inventory plugin stub. See [`inventory/README.md`](inventory/README.md).

## Notes

- EE/DE image paths target AAP 2.7 (`ansible-automation-platform-27/...`). Adjust tags/paths for other releases.
- `ansible.cfg` shows optional project-level defaults (callbacks, inventory plugins, etc.); most options are commented out.
- Prefer passing secrets via extra vars, prompts, or a vault—avoid committing real credentials.
