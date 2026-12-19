# Project 3 · A small Azure landing zone (real tenant, cost 0)

Built on 19 Dec 2026 in Ana's own Azure tenant (pay-as-you-go subscription, budget alert at 1 SEK).
Only free resources: management groups, Azure Policy assignments, an empty resource group.

## What exists in Azure
```
Tenant Root Group
└── alz                        policy: rg-eu-only (resource groups only in EU regions)
    ├── platform               (empty: shared network, identity, logs would go here)
    ├── landingzones           (empty: where workloads land; ALZ splits it into Corp / Online)
    └── sandbox                policy: sandbox-no-costly (no VMs, public IPs, firewall, Bastion, VPN gateways)
        └── Azure subscription 1
            └── rg-test-se (swedencentral, empty)
```

## Tested (Cloud Shell)
| Attempt | Result |
|---|---|
| `az group create -n rg-test-us -l eastus` | RequestDisallowedByPolicy (rg-eu-only, inherited from alz) |
| `az group create -n rg-test-se -l swedencentral` | Succeeded |
| `az network public-ip create -g rg-test-se -n pip-test -l swedencentral` | RequestDisallowedByPolicy (sandbox-no-costly) |

## Files
- `01_management_groups.sh` · hierarchy + move subscription to sandbox (run 19 Dec)
- `02_policies.sh` · policy assignments. R1 and R3 applied; R2 (owner tag) NOT applied yet

## Ideas to explain
- A policy **definition** is Microsoft's rule; an **assignment** is us applying it at a scope with parameters.
- Assignments are inherited downwards. Put each rule at the highest level where it must always hold, and no higher.
- `--scope` decides where: management group, subscription, resource group or resource.

## Honest limits
- No hub network, firewall, logging, identity or RBAC design: those are the paid / larger parts of a real ALZ.
- Built by hand with Azure CLI, not with the official ALZ accelerator (Bicep/Terraform).
- Manual prerequisite: Entra ID > Properties > "Access management for Azure resources" = Yes (can be switched off).
