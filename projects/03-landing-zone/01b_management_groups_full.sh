#!/usr/bin/env bash
# Paso 1 (versión completa) · Jerarquía recomendada por Microsoft (coste: 0)
# Cuenta "rachel" (free account con crédito), 20 dic 2026. Se ejecuta en Azure Cloud Shell (Bash).
# Fuente: Learn, Cloud Adoption Framework > Management groups (consultado 20 dic 2026)
# https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ready/landing-zone/design-area/resource-org-management-groups
#
# Resultado:
#   Tenant Root Group
#   └── alz                    raíz intermedia (las policies de toda la organización van aquí)
#       ├── platform           servicios comunes
#       │   ├── management     logs y monitorización
#       │   ├── connectivity   red hub, firewall, DNS
#       │   ├── identity       identidad
#       │   └── security       herramientas de seguridad / SIEM (posición bajo platform: confianza MODERADA)
#       ├── landingzones       donde aterrizan los workloads
#       │   ├── corp           apps internas (conectadas a la red de la empresa)
#       │   └── online         apps públicas (de cara a internet)
#       ├── sandbox            pruebas; aquí va la suscripción
#       └── decommissioned     subscriptions dadas de baja
# "Local" (también en Learn) no se crea: no verificado qué es.
# Solo se crean grupos vacíos: ninguno tiene subscription salvo sandbox.
set -euo pipefail

az account management-group create --name alz --display-name "ALZ (organization root)"

for mg in platform landingzones sandbox decommissioned; do
  az account management-group create --name "$mg" --display-name "$mg" --parent alz
done

for mg in management connectivity identity security; do
  az account management-group create --name "$mg" --display-name "$mg" --parent platform
done

for mg in corp online; do
  az account management-group create --name "$mg" --display-name "$mg" --parent landingzones
done

# Mover la suscripción al grupo sandbox: hereda lo que se asigne a sandbox y a alz.
SUB_ID=$(az account show --query id -o tsv)
az account management-group subscription add --name sandbox --subscription "$SUB_ID"

# Dibujar el árbol (mismo código que show_tree.sh)
az account management-group show --name alz --expand --recurse -o json | jq -r '
def desc:
  {"alz":"raíz intermedia: normas de toda la organización",
   "platform":"servicios comunes", "management":"logs, monitorización",
   "connectivity":"red hub, firewall, DNS", "identity":"identidad",
   "security":"herramientas de seguridad / SIEM",
   "landingzones":"donde aterrizan los workloads",
   "corp":"apps internas, conectadas a la red de la empresa",
   "online":"apps públicas, de cara a internet",
   "sandbox":"pruebas", "decommissioned":"subscriptions que se dan de baja"}[.name]
  // (if ((.type // "") | test("subscriptions")) then "subscription" else "" end);
def line($pre):
  ($pre + (.displayName // .name)) as $l | desc as $x
  | if $x == "" then $l else $l + (" " * ([2, 42 - ($l | length)] | max)) + "(" + $x + ")" end;
def tree($p):
  (.children // []) as $c
  | range(0; $c | length) as $i
  | ($i == ($c | length) - 1) as $last
  | ($c[$i] | line($p + (if $last then "└── " else "├── " end))),
    ($c[$i] | tree($p + (if $last then "    " else "│   " end)));
"Tenant Root Group", line("└── "), tree("    ")'
