#!/usr/bin/env bash
# Paso 2 · Reglas de la plataforma con Azure Policy (coste: 0)
# Las políticas se asignan a un grupo de gestión y se HEREDAN hacia abajo:
# todo lo que aterrice debajo las cumple sin que cada equipo tenga que acordarse.
set -euo pipefail

MG_ROOT=/providers/Microsoft.Management/managementGroups/alz
MG_SANDBOX=/providers/Microsoft.Management/managementGroups/sandbox

# Busca el ID de una política integrada (built-in) por su nombre visible.
builtin() { az policy definition list --query "[?displayName=='$1'].name | [0]" -o tsv; }

# R1 (toda la organización) · APLICADA Y PROBADA el 19 dic 2026:
# los grupos de recursos solo pueden crearse en regiones de la UE.
#   Prueba: az group create -n rg-test-us -l eastus        -> RequestDisallowedByPolicy (bloqueado)
#           az group create -n rg-test-se -l swedencentral -> Succeeded
# (La política "Allowed locations" cubre recursos, NO grupos de recursos; por eso se usa esta.)
az policy assignment create --name rg-eu-only --display-name "Resource groups only in EU" \
  --scope "$MG_ROOT" --policy "$(builtin 'Allowed locations for resource groups')" \
  --params '{"listOfAllowedLocations":{"value":["swedencentral","northeurope","westeurope"]}}'

# --- Pendientes (aún NO aplicadas) ---
# R2 (toda la organización): cada grupo de recursos debe llevar la etiqueta "owner" (quién responde).
az policy assignment create --name rg-require-owner --display-name "Resource groups need an owner tag" \
  --scope "$MG_ROOT" --policy "$(builtin 'Require a tag on resource groups')" \
  --params '{"tagName":{"value":"owner"}}'

# R3 (solo sandbox) · APLICADA POR ANA Y PROBADA el 19 dic 2026: prohibido lo que cobra por hora.
#   Prueba: az network public-ip create -g rg-test-se -n pip-test -l swedencentral -> RequestDisallowedByPolicy
az policy assignment create --name sandbox-no-costly --display-name "Sandbox: no costly resources" \
  --scope "$MG_SANDBOX" --policy "$(builtin 'Not allowed resource types')" \
  --params '{"listOfResourceTypesNotAllowed":{"value":[
    "Microsoft.Network/azureFirewalls",
    "Microsoft.Network/virtualNetworkGateways",
    "Microsoft.Network/bastionHosts",
    "Microsoft.Network/publicIPAddresses",
    "Microsoft.Compute/virtualMachines"]}}'

az policy assignment list --scope "$MG_ROOT" --query "[].displayName" -o tsv
az policy assignment list --scope "$MG_SANDBOX" --query "[].displayName" -o tsv
