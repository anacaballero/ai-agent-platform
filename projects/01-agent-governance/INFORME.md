# Informe · Proyecto 1: gobernanza de agentes de IA
Para: Ana · 16 dic 2026 · Estado: plan, aún sin construir · Coste: 0 €
Etiquetas: HECHO = verificado; INFERENCIA = mi deducción; SUPUESTO = por confirmar.

## 1. Resumen en 5 líneas
- Qué es: un registro de agentes de IA (quién es cada uno, qué puede hacer) más un script que aplica las reglas y deja un log.
- Para qué: el 22 dic poder decir "lo he montado yo" en gobernanza, que Björn pidió y que no conocías.
- Cuánto: 2–3 h en 9 pasos de ~20 min, con Python 3.12.3 (HECHO: verificado en tu Ubuntu), sin instalar nada.
- Qué NO es: no es un sistema en producción ni tiene usuarios reales.
- Riesgo principal: el tiempo y tus tokens hasta jue 17 dic 20:00; por eso pasos cortos.

## 2. Qué es gobernanza de IA (intuición primero)
Imagina un trabajador nuevo. RR. HH. apunta su nombre, su jefe, qué puede hacer y hasta cuánto puede gastar sin permiso. Si pide algo fuera de eso, se le dice que no, y queda apuntado. Con un agente de IA pasa igual, pero el "trabajador" puede actuar muy rápido y sin cansarse. La gobernanza responde a tres preguntas:
1. ¿Quién puede hacer qué? 2. ¿Quién responde si falla? 3. ¿Cómo se demuestra lo ocurrido?
Idea de Arc Theory (HECHO, de tus notas de la 1ª entrevista): "lo que debe cumplirse, en código; el modelo solo interpreta". El modelo no decide los permisos: los decide un script con reglas escritas.

## 3. Qué es un registry (registro)
Un archivo con una ficha por agente. Ejemplo real de lo que escribiremos (datos ficticios):
```
{"id": "email-sender", "owner": "ana", "model": "ejemplo",
 "allowed_actions": ["send_email"], "daily_budget_eur": 5,
 "autonomy": 2, "impact": 3}
```
- `owner`: quién responde si falla. `allowed_actions`: su alcance. `daily_budget_eur`: tope de gasto al día.
- `autonomy` (1–3): cuánto actúa sin que nadie lo mire. `impact` (1–3): cuánto daño puede hacer una acción mala.

## 4. Las reglas, con ejemplos
Riesgo = autonomía × impacto: convención NUESTRA para el ejercicio (la fórmula exacta no está verificada en la documentación de Microsoft; no la atribuyas a Microsoft en la entrevista). Ejemplo: `email-sender` = 2×3 = 6.
| Regla | Pregunta | Resultado | Ejemplo |
|---|---|---|---|
| R1 | ¿Está en el registro? | no → DENY | agente `bot-x` no existe: DENY |
| R2 | ¿La acción está en su alcance? | no → DENY | `report-writer` pide `send_email`: DENY |
| R3 | ¿Gasto del día + coste ≤ presupuesto? | no → DENY | ya gastó 4,8 € de 5 y pide 0,5 €: DENY |
| R4 | ¿Riesgo ≥ 6? | sí → NEEDS_HUMAN | `email-sender` (6): lo aprueba una persona |
| R5 | Nada de lo anterior | ALLOW | `report-writer` pide `read_data`: ALLOW |
Cada decisión se escribe en `audit.log.jsonl` (una línea por decisión: fecha, agente, acción, resultado, regla). Solo se añade, nunca se edita: así se puede demostrar qué pasó.

## 5. Plan paso a paso (uno por mensaje; tú predices y pegas la salida)
1. Ver el repo (`ls`). 2. Escribir `registry.json` (3 agentes). 3. `govern.py` con R1 y probarlo. 4. Añadir R2. 5. Añadir R3 con gasto guardado en `state.json`. 6. Añadir R4. 7. Añadir el log y leerlo. 8. Tests con `python3 -m unittest`, uno por regla. 9. README: cómo se lo explicas a Björn.
Cada paso termina con algo que ves funcionar.

## 6. Roadmap hasta la entrevista (propuesta, ajustable)
mié 16–jue 17: proyecto 1 · vie 18–sáb 19: proyecto 2 (contenedor Docker con límites y trazas) · dom 20–lun 21: proyecto 3 (landing zone) + historia STAR "discrepé" + simulacro · mar 22, 10:30: entrevista con Björn.

## 7. Herramientas y habilidades
Herramientas: Python, JSON/JSONL, git/GitHub, unittest; luego Docker, OpenTelemetry, Azure Policy/RBAC.
Habilidades (INFERENCIA: salen de lo que Björn dijo del puesto —arquitectura, gobernanza, logging, orquestación, plataforma—, no de una oferta concreta): gobernanza como código, mínimo privilegio, clasificación de riesgo, auditoría y logging, supervisión humana, pruebas, documentación. Si pegas una oferta, las ajusto una a una.

## 8. Qué podrás decir (honesto)
"He montado en local un registro de agentes con dueño, alcance, presupuesto y nivel de riesgo, y un script que aplica reglas y deja un log de auditoría. Es un ejercicio de aprendizaje, no un sistema en producción."
No digas: que lo has usado con clientes, que está en producción, ni que has desplegado nada en Azure.
Conexión con Azure para contarla (verificar nombres en Microsoft Learn antes): registro ≈ inventario de agentes con dueño; R2 ≈ mínimo privilegio (RBAC); R3 ≈ cuotas; R4 ≈ aprobación humana; log ≈ trazas y auditoría.

## 9. Límites
Sin autenticación real, sin varios procesos a la vez, sin identidades; los agentes son ficticios (SUPUESTO: opción A; si eliges B, usamos los tuyos con las salvedades de AGENTS.md).

## 10. Si no se hace
Llegas habiendo leído, no hecho; sin respuesta a "¿quién responde si el agente falla?"; y el tema que dijiste no conocer sigue sin cubrir.

## 11. Pendiente de Ana
Elegir A (ejemplos, recomendado) o B (tus agentes). Luego, paso 1.
