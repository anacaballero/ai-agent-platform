#!/usr/bin/env bash
# Dibuja el árbol de management groups bajo "alz" (solo lee, coste 0).
# az no tiene un comando que dibuje árboles: pedimos el JSON y jq lo pinta.
az account management-group show --name alz --expand --recurse -o json | jq -r '
def tree($p):
  (.children // []) as $c
  | range(0; $c | length) as $i
  | ($i == ($c | length) - 1) as $last
  | ($p + (if $last then "└── " else "├── " end) + $c[$i].displayName
       + (if ($c[$i].type | test("subscriptions")) then "   [subscription]" else "" end)),
    ($c[$i] | tree($p + (if $last then "    " else "│   " end)));
.displayName, tree("")'
