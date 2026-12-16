# Proyecto 1 · Gobernanza de agentes de IA (local, gratis)

Estado: ○ por empezar · Duración estimada: 2–3 h en pasos de ~20 min · Coste: 0 €
Requisitos: Python 3.12.3 (verificado en la máquina de Ana, WSL Ubuntu), sin librerías externas.

## 1. Qué problema resuelve
Con agentes de IA, tres preguntas deben tener respuesta escrita y comprobable:
1. ¿Quién puede hacer qué? (alcance de cada agente)
2. ¿Quién responde si falla? (dueño)
3. ¿Cómo se demuestra lo que pasó? (log)
Principio de Arc Theory: "lo que debe cumplirse, en código; el modelo solo interpreta". Aquí las reglas las aplica un script, no el modelo.

## 2. Qué construimos (dos piezas)
- `registry.json`: registro de agentes. Por agente: id, descripción, dueño, modelo, acciones permitidas (alcance), presupuesto diario, autonomía (1–3), impacto (1–3).
- `govern.py`: recibe una petición (agente + acción + coste) y decide ALLOW / DENY / NEEDS_HUMAN. Cada decisión se añade a `audit.log.jsonl` (una línea JSON por decisión; solo se añade, nunca se edita).

## 3. Reglas (en este orden; la primera que salta decide)
| Id | Regla | Resultado |
|---|---|---|
| R1 | El agente no está en el registro | DENY |
| R2 | La acción no está en su alcance | DENY |
| R3 | Gasto del día + coste de la petición > presupuesto | DENY |
| R4 | Riesgo = autonomía × impacto ≥ 6 | NEEDS_HUMAN |
| R5 | Ninguna anterior | ALLOW |
Origen de la fórmula de riesgo y del inventario con dueño: Cloud Adoption Framework de Microsoft (gobernanza de agentes), ver DECISIONS.md D-5.

## 4. Agentes de ejemplo (ficticios, para practicar)
- `report-writer`: lee datos, redacta informes. Autonomía 1, impacto 1.
- `email-sender`: envía correos a clientes. Autonomía 2, impacto 3.
- `data-cleaner`: modifica una base de datos. Autonomía 3, impacto 3.
No son sistemas reales de Ana. Prohibido en el repo mencionar clientes reales o datos reales.

## 5. Pasos (uno por mensaje con Ana; ella predice y pega la salida)
1. Ver el repo y la carpeta (`ls`).
2. Escribir `registry.json` con los 3 agentes (leemos el contenido real antes de explicarlo).
3. Escribir `govern.py` solo con R1 y probar con un agente que no existe.
4. Añadir R2 y probar una acción fuera de alcance.
5. Añadir R3 (presupuesto) con un estado de gasto guardado en `state.json`.
6. Añadir R4 (riesgo) y ver cuándo pide humano.
7. Añadir el log `audit.log.jsonl` y leerlo: ¿se puede reconstruir qué pasó?
8. Tests (`python3 -m unittest`): una prueba por regla.
9. Escribir el README del proyecto con cómo lo explicará en la entrevista.

## 6. Qué podrá decir Ana el 22 dic (honesto)
"He montado en local un registro de agentes con dueño, alcance, presupuesto y riesgo, y un script que aplica las reglas y deja un log de auditoría. Es un ejercicio de aprendizaje, no un sistema en producción."
Límites: no gestiona identidades reales, ni autenticación, ni concurrencia; el estado en un fichero no sirve para varios procesos.

## 7. Cómo conecta con Azure (para contarlo, sin haberlo desplegado)
Registro ≈ inventario de agentes con dueño; R2 ≈ mínimo privilegio (RBAC); R3 ≈ presupuestos/cuotas; R4 ≈ aprobación humana; log ≈ trazas/auditoría. Verificar nombres exactos de servicios en Microsoft Learn antes de citarlos.
