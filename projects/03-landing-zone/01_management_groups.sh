#!/usr/bin/env bash
# Paso 1 · Jerarquía de grupos de gestión (coste: 0)
# Se ejecuta en Azure Cloud Shell (Bash), que ya trae `az` y la sesión iniciada.
#
# Resultado:
#   Tenant Root Group
#   └── alz            (raíz de la organización; ALZ = Azure Landing Zone)
#       ├── platform       (lo compartido: red, identidad, gestión)
#       ├── landingzones   (donde aterrizan las cargas: apps, agentes)
#       └── sandbox        (pruebas; aquí va la suscripción de Ana)
#
# Requisito previo (hecho a mano el 19 dic): Entra ID > Properties >
# "Access management for Azure resources" = Yes, para tener permiso en la raíz.
set -euo pipefail

az account management-group create --name alz --display-name "ALZ (organization root)"

for mg in platform landingzones sandbox; do
  az account management-group create --name "$mg" --display-name "$mg" --parent alz
done

# Mover la suscripción al grupo sandbox: hereda lo que se asigne a sandbox y a alz.
SUB_ID=$(az account show --query id -o tsv)
az account management-group subscription add --name sandbox --subscription "$SUB_ID"

# Comprobar el árbol
az account management-group show --name alz --expand --recurse \
  --query "children[].{name:name, children:children[].name}" -o json
