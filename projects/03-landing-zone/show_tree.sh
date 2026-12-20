#!/usr/bin/env bash
# Dibuja el árbol de management groups bajo "alz", con una descripción de cada uno (solo lee, coste 0).
# az no tiene un comando que dibuje árboles: pedimos el JSON y jq lo pinta.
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
