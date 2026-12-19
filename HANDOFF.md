# HANDOFF · 19 dic 2026, ~18:00 (Madrid)
## Estado
- Proyecto 1 (gobernanza local) y 2 (contenedor Docker) CONSTRUIDOS y ejecutados por Ana (16–17 dic). README + INTERVIEW_NOTES escritos; Ana aún NO los ha leído/contado con sus palabras.
- Proyecto 3 (landing zone) HECHO EN AZURE REAL hoy: ver projects/03-landing-zone/README.md.
  - Cuenta: no elegible para cuenta gratuita → pay-as-you-go, budget `budget-1eur` (1 SEK, alerta 100 %). Gasto 0.
  - Grupos de gestión alz > platform / landingzones / sandbox; suscripción en sandbox.
  - Policies: rg-eu-only en alz (probada), sandbox-no-costly en sandbox (aplicada por Ana, probada con public IP).
  - Ana trabaja en su Chrome (extensión de Claude conectada) y Cloud Shell (Bash, sin storage).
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
