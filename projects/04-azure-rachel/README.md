# Azure en la cuenta "rachel" (free account con crédito) · 20 dic 2026

Repetir el agente (Container Apps Job + trazas) y Foundry en la segunda cuenta. Tenant rachellarunnergmail.onmicrosoft.com,
"Azure subscription 1". No tocar pago ni pulsar "Upgrade". Cloud Shell Bash SIN storage (el código vive en GitHub).

## Pasos (numeración única, la misma que usa Ana; todo ejecutado por Ana en Cloud Shell salvo el paso 6.2)

### ✓ 1. Comprobar que estamos en la cuenta rachel (`az account show`)

### ✓ 2. Landing zone + policy
- 2.1 Árbol estándar de Microsoft: alz > platform [management (para los logs), connectivity, identity, security],
  landingzones [corp, online], sandbox, decommissioned. Script: `../03-landing-zone/01b_management_groups_full.sh`.
- 2.2 Mover "Azure subscription 1" (la única) a sandbox. Los grupos de platform quedan vacíos.
- Policy `rg-eu-only` en alz (`../03-landing-zone/02_policies.sh`, solo R1). Probada: eastus → RequestDisallowedByPolicy.
- NO se aplicó `sandbox-no-costly`: el environment tiene IP pública gestionada (staticIp) y podría bloquearlo (inferencia).

### ✓ 3. Providers + resource group del agente
- Providers: Microsoft.App, Microsoft.OperationalInsights, Microsoft.Insights, Microsoft.CognitiveServices.
- `rg-agent-sandbox` (swedencentral, tags owner=ana purpose=arc-prep).

### ✓ 4. Container Apps environment + caja negra (logs centrales)
4.0 Environment `env-agent-sandbox` (Consumption). La CLI actual no crea Log Analytics: quedó sin destino de logs.
La caja negra va APARTE del environment (imita platform › management); el environment solo se conecta a ella:
```bash
# 4.1 carpeta de la caja negra (torre de control). Va en la MISMA subscription: en el estándar iría en una
#     subscription propia dentro de platform › management, pero solo tenemos una (decidido 20 dic ~20:05)
az group create --name rg-platform-management --location swedencentral --tags owner=ana purpose=platform-logs
# 4.2 la caja negra (Log Analytics workspace)
az monitor log-analytics workspace create --resource-group rg-platform-management --workspace-name law-platform --location swedencentral
# 4.3 su dirección y su llave
LAW_ID=$(az monitor log-analytics workspace show -g rg-platform-management -n law-platform --query customerId -o tsv)
LAW_KEY=$(az monitor log-analytics workspace get-shared-keys -g rg-platform-management -n law-platform --query primarySharedKey -o tsv)
# 4.4 conectar el environment a la caja negra
az containerapp env update --name env-agent-sandbox --resource-group rg-agent-sandbox \
  --logs-destination log-analytics --logs-workspace-id "$LAW_ID" --logs-workspace-key "$LAW_KEY"
```
Resultado: destination=log-analytics, customerId 06219ae6-… (sharedKey sale null: Azure no devuelve secretos).

### ✓ 5. Agente v1 en Azure (20 dic 23:39 UTC)
5.1 Crear el job `job-agent` (Manual, image v1, 0.25 CPU / 0.5Gi, timeout 120 s, sin reintentos, args "write a report" "net").
5.2 Ejecutarlo: `az containerapp job start --name job-agent --resource-group rg-agent-sandbox`.
5.3 Leer la caja negra con KQL. `ContainerAppConsoleLogs_CL` es la tabla donde caen los print del contenedor
(`_CL` = Custom Log); `Log_s` es la columna de texto. Solo aparece en el comando; la salida muestra Log_s, TableName, TimeGenerated.
```bash
az monitor log-analytics query --workspace "$LAW_ID" --analytics-query "ContainerAppConsoleLogs_CL
  | where TimeGenerated > ago(1h) | project TimeGenerated, Log_s | order by TimeGenerated asc" -o table
```
Resultado: spans agent_run > choose_action / check_network (mismo trace_id) y
{"action": "write_report", "running_as_user": "agent", "user_id": 1000, "network": "reachable"}.
Diferencia con el portátil: allí --network none daba "blocked"; en Container Apps la salida a internet está abierta por defecto.

### ✓ 6. Agente v2: trazas a Application Insights (21 dic)
v1 y v2 hacen lo mismo; v2 ADEMÁS envía las trazas a App Insights si existe APPLICATIONINSIGHTS_CONNECTION_STRING.
Analogías: caja negra = law-platform (guarda); buzón = App Insights (recibe, guarda en la caja negra y dibuja).
- 6.1 Código v2 (agent.py + Dockerfile).
- 6.2 WSL: `git fetch` + `git checkout claude/project-thread-lq4q38`, `docker build -t ghcr.io/anacaballero/contained-agent:v2 projects/02-contained-agent`,
  `docker push …:v2` → digest sha256:535beaae463e… (token de 7 días aún válido).
- 6.3 Buzón (coste ~0: se factura como ingesta de Log Analytics, 5 GB/mes gratis):
```bash
LAW_RID=$(az monitor log-analytics workspace show -g rg-platform-management -n law-platform --query id -o tsv)
az monitor app-insights component create --app appi-agent-sandbox --resource-group rg-agent-sandbox \
  --location swedencentral --workspace "$LAW_RID" --application-type web
```
- 6.4 Job a v2 con secret (la connection string nunca en claro ni en el repo):
```bash
CS=$(az monitor app-insights component show --app appi-agent-sandbox -g rg-agent-sandbox --query connectionString -o tsv)
az containerapp job secret set --name job-agent -g rg-agent-sandbox --secrets appinsights-cs="$CS"
az containerapp job update --name job-agent -g rg-agent-sandbox --image ghcr.io/anacaballero/contained-agent:v2 \
  --set-env-vars APPLICATIONINSIGHTS_CONNECTION_STRING=secretref:appinsights-cs
az containerapp job start --name job-agent -g rg-agent-sandbox
```
- 6.5 Traza leída (21 dic 18:35 UTC) en las tablas App* de law-platform:
```bash
az monitor log-analytics query --workspace "$LAW_ID" --analytics-query "union AppRequests, AppDependencies
| where TimeGenerated > ago(1h) | project TimeGenerated, Name, DurationMs, Id, ParentId, OperationId | order by TimeGenerated asc" -o table
```
  Resultado: agent_run (6 ms) > choose_action (0 ms) + check_network (5 ms), mismo OperationId; ParentId de los hijos = Id de agent_run.

Primer paso de cada sesión de Cloud Shell (sin storage se olvida): 
`az config set extension.use_dynamic_install=yes_without_prompt` y `az config set extension.dynamic_install_allow_preview=true`.

### ○ 7. Agente en Foundry con modelo pequeño (precio antes)
- 7.0 ✓ Cuota (21 dic 23:40, `az cognitiveservices usage list --location swedencentral`): GlobalStandard y DataZoneStandard = 0
  (cuenta gratuita); **OpenAI.Standard.gpt-4o-mini = 200** (regional, Sweden Central). → Único camino sin pagar:
  desplegar gpt-4o-mini con SKU **Standard** en swedencentral (los datos no salen de Suecia). Precio oficial no visible
  en la web (salía `$-`); una prueba de 10–20 mensajes cuesta céntimos. Confirmar precio en el portal al desplegar.
- Siguiente: crear recurso/proyecto Foundry en rg-agent-sandbox (swedencentral), desplegar gpt-4o-mini Standard, crear agente.

### Al acabar: borrar rg-agent-sandbox y rg-platform-management.

## Para la entrevista (honesto)
"In my sandbox the workspace sits in a separate platform resource group; in a real landing zone it would be the central
workspace in the management subscription, usually wired by a DINE policy."
