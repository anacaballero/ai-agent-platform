# HANDOFF · 19 dic 2026, ~18:00 (Madrid)
## Estado
- Proyecto 1 (gobernanza local) y 2 (contenedor Docker) CONSTRUIDOS y ejecutados por Ana (16–17 dic). README + INTERVIEW_NOTES escritos; Ana aún NO los ha leído/contado con sus palabras.
- Proyecto 3 (landing zone) HECHO EN AZURE REAL hoy: ver projects/03-landing-zone/README.md.
  - Cuenta: no elegible para cuenta gratuita → pay-as-you-go, budget `budget-1eur` (1 SEK, alerta 100 %). Gasto 0.
  - Grupos de gestión alz > platform / landingzones / sandbox; suscripción en sandbox.
  - Policies: rg-eu-only en alz (probada), sandbox-no-costly en sandbox (aplicada por Ana, probada con public IP).
  - Ana trabaja en su Chrome (extensión de Claude conectada) y Cloud Shell (Bash, sin storage).
## 19 dic tarde (hilo "Montar agentes en Azure para Arc Theory") · paso 0a EN CURSO
- Costes verificados (Learn, 19 dic): Container Apps cuota gratis 180.000 vCPU-s + 360.000 GiB-s/mes por suscripción; Log Analytics 5 GB/mes gratis por cuenta de facturación; Foundry: agentes sin cargo, solo tokens (gpt-4.1-nano 0,10/0,40 $ por 1M según azurespeed.com, CONFIRMAR en portal).
- Hecho por Ana: `docker tag contained-agent ghcr.io/anacaballero/contained-agent:v1`, token GitHub (write:packages, 7 días, NO está en el repo), `docker login ghcr.io`, `docker push` (digest sha256:b871854bd6d1…), package puesto PÚBLICO (comprobado: descarga anónima OK).
- Azure: providers Microsoft.App y Microsoft.OperationalInsights registrados; resource group `rg-agent-sandbox` (swedencentral, tags owner=ana purpose=arc-prep) creado.
- Pendiente: `az containerapp env create --name env-agent-sandbox --resource-group rg-agent-sandbox --location swedencentral` (Ana no confirmó si lo ejecutó) → `az containerapp job create` (Manual, image ghcr.io/anacaballero/contained-agent:v1, --cpu 0.25 --memory 0.5Gi, args "write a report" net) → `az containerapp job start` → logs con Log Analytics (ContainerAppConsoleLogs_CL). Al final: borrar `rg-agent-sandbox`.
- Ana se perdió con GitHub Actions/yml: descartado. Ir paso a paso: analogía (portátil ↔ Azure: Docker Desktop = environment, docker run = Job, pantalla = Log Analytics), explicar cada palabra en tabla, un comando por mensaje.

## Siguiente paso exacto
0. DOMINGO 20 dic (Ana eligió "los dos" a las 18:10 del 19 dic):
   a) Agente del proyecto 2 en Azure Container Apps dentro de la landing zone. ANTES: verificar en Learn/precios la cuota gratis de Container Apps y cómo evitar ACR de pago (p. ej. imagen en ghcr.io) y Log Analytics. Comprobar que las policies de sandbox no lo bloquean.
   b) Agente sencillo en Microsoft Foundry con un modelo pequeño. ANTES: confirmar coste por tokens y regiones; avisar a Ana del coste estimado y esperar su OK. Budget actual 1 SEK: decidir con ella si subirlo.
   Mismo método: código completo antes de ejecutar, términos técnicos en inglés, parar si se pierde.
1. Ana cuenta el proyecto 3 en 1–2 min con sus palabras (borrador en inglés dado en el chat: "I set up a small landing zone in my own Azure tenant...").
2. Verificar en Microsoft Learn el modelo Corp/Online de landingzones antes de usarlo en la entrevista.
3. Repaso proyecto 1 (INTERVIEW_NOTES) y proyecto 2.
4. Historia STAR "discrepé y mantuve mi criterio" (solo Ana) + simulacro con Björn (lunes 21).
## Cómo enseñarle (lo ha pedido hoy)
- Términos técnicos en INGLÉS (workload, policy, scope…), explicación en español.
- Si dice "espera/no entiendo": parar, recapitular con analogía, un concepto, y no aplicar nada hasta que lo entienda.
- Código completo antes de ejecutar; pedirle predicción.
## Dudas abiertas
- ¿Desactivar "Access management for Azure resources" al terminar? (recomendado tras la entrevista)
- "Fabric AI" que mencionó: probablemente Microsoft Fabric; no confirmado.
