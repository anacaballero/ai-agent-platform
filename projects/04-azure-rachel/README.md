# Azure en la cuenta "rachel" (free account con crédito) · 20 dic 2026

Repetir el agente (Container Apps Job + trazas) y Foundry en la segunda cuenta. Tenant rachellarunnergmail.onmicrosoft.com,
"Azure subscription 1". No tocar pago ni pulsar "Upgrade". Cloud Shell Bash SIN storage (el código vive en GitHub).

## Hecho (20 dic, todo ejecutado por Ana en Cloud Shell)
1. Landing zone completa: `../03-landing-zone/01b_management_groups_full.sh` (árbol CAF; subscription en sandbox).
2. Policy `rg-eu-only` en alz (ver `../03-landing-zone/02_policies.sh`, solo R1). Probada: eastus → RequestDisallowedByPolicy.
   NO se aplicó `sandbox-no-costly`: el Container Apps environment tiene IP pública gestionada (staticIp) y podría bloquearlo (inferencia).
3. Providers: Microsoft.App, Microsoft.OperationalInsights, Microsoft.Insights, Microsoft.CognitiveServices.
4. `rg-agent-sandbox` (swedencentral, tags owner=ana purpose=arc-prep).
5. Environment `env-agent-sandbox` (Consumption). La CLI actual NO crea Log Analytics: dejó destination=azure-monitor sin destino.
6. "Logs centrales" imitando platform › management:
```bash
az group create --name rg-platform-management --location swedencentral --tags owner=ana purpose=platform-logs
az monitor log-analytics workspace create --resource-group rg-platform-management --workspace-name law-platform --location swedencentral
LAW_ID=$(az monitor log-analytics workspace show -g rg-platform-management -n law-platform --query customerId -o tsv)
LAW_KEY=$(az monitor log-analytics workspace get-shared-keys -g rg-platform-management -n law-platform --query primarySharedKey -o tsv)
az containerapp env update --name env-agent-sandbox --resource-group rg-agent-sandbox \
  --logs-destination log-analytics --logs-workspace-id "$LAW_ID" --logs-workspace-key "$LAW_KEY"
```
   Resultado: destination=log-analytics, customerId 06219ae6-… (sharedKey sale null: Azure no devuelve secretos).

7. Job `job-agent` (Manual, image v1, 0.25 CPU / 0.5Gi, timeout 120 s, sin reintentos, args "write a report" "net") creado y ejecutado (20 dic 23:39 UTC).
   Logs leídos en law-platform con KQL:
```bash
az monitor log-analytics query --workspace "$LAW_ID" --analytics-query "ContainerAppConsoleLogs_CL
  | where TimeGenerated > ago(1h) | project TimeGenerated, Log_s | order by TimeGenerated asc" -o table
```
   Resultado: spans agent_run > choose_action / check_network (mismo trace_id) y
   {"action": "write_report", "running_as_user": "agent", "user_id": 1000, "network": "reachable"}.
   Diferencia con el portátil: allí --network none daba "blocked"; en Container Apps la salida a internet está abierta por defecto.

## Siguiente
- (hecho) Job manual con `ghcr.io/anacaballero/contained-agent:v1` (--cpu 0.25 --memory 0.5Gi), `az containerapp job start`, leer logs en law-platform (tabla ContainerAppConsoleLogs_CL).
- Luego Application Insights + agent.py v2; luego Foundry (precio antes).
- Al acabar: borrar rg-agent-sandbox y rg-platform-management.

## Para la entrevista (honesto)
"In my sandbox the workspace sits in a separate platform resource group; in a real landing zone it would be the central
workspace in the management subscription, usually wired by a DINE policy."
