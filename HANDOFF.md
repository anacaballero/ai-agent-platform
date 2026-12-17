# HANDOFF · 17 dic 2026, ~01:25 (Madrid)
## Hecho
- Repo montado: https://github.com/anacaballero/ai-agent-platform (privado). Ana lo tiene clonado en WSL Ubuntu: ~/projects/ai-agent-platform. Python 3.12.3 verificado en su máquina.
- Proyecto 1 (gobernanza), carpeta projects/01-agent-governance/: SPEC.md, INFORME.md, registry.json (3 agentes ficticios, riesgo por agente y por acción), govern.py (reglas R1 agente en registro, R2 alcance, R3 presupuesto diario con state.json, R4 riesgo autonomía×impacto ≥ 6 pide persona, log audit.log.jsonl), test_govern.py (7 tests; pasan en el entorno de Claude).
- Ana ejecutó ella misma: py/python3 --version, git clone, git pull, govern.py (R1, R2) y el log (2 líneas). Entiende: registry, R1–R4, de dónde salen autonomy/impact, el log.
- Decisiones: D-7 (agentes de ejemplo), D-8 (riesgo por agente y acción). La fórmula autonomía×impacto es convención NUESTRA, no verificada como definición de Microsoft: no atribuirla a Microsoft.

## Proyecto 2 (projects/02-contained-agent) · estado a las 01:15
- Docker Desktop (Windows) con integración WSL activada para Ubuntu; `docker --version` = 29.6.2 en el Ubuntu de Ana. (Antes "not found": Docker Desktop cerrado / terminal vieja.)
- Hecho y ejecutado por Ana: imagen `contained-agent` (Dockerfile: python:3.12-slim, usuario `agent`), 1) usuario sin privilegios (agent, no root), 2) límite de memoria (`--memory 30m --memory-swap 30m`, pidiendo 50 MB -> exit 137), 3) sin red (`--network none` -> network: blocked; con red normal: reachable), 4) disco de solo lectura (`--read-only` -> filesystem: read-only; sin la opción: writable).
- Hecho también: comando final con todas las barandillas juntas (memory 100m, cpus 0.5, network none, read-only) -> memory_used_mb 20, network blocked, filesystem read-only, running_as_user agent. Ana lo ejecutó (01:16).
- Trazas OpenTelemetry HECHAS y ejecutadas por Ana en el contenedor (4 spans: agent_run padre + choose_action, check_network, check_write). README.md e INTERVIEW_NOTES.md del proyecto 2 escritos (borrador, Ana no los ha leído aún). PROYECTO 2 CERRADO salvo su revisión.
- Comando de referencia (desde projects/02-contained-agent): `docker build -t contained-agent . && docker run --rm --memory 30m --memory-swap 30m --network none contained-agent "write a report" 50 net`

## Dónde se quedó en el proyecto 1 (importante)
- Ana NO ha ejecutado los tests ni entiende aún cómo `python3 -m unittest -v` encuentra test_govern.py. Se le explicó (inspector que abre test*.py y ejecuta funciones test_*) pero dijo "acabamos aquí con esto" a las 00:37: se paró en los tests. NO insistir con tests; son un extra opcional.
## Siguiente paso exacto
1. Preguntarle (menú): (a) paso 9 = README del proyecto 1 con cómo contarlo en la entrevista, (b) retomar tests con un solo test, (c) pasar al proyecto 2 (contenedor Docker con límites y trazas).
2. Recomendado: (a), luego proyecto 2.
## Cómo enseñarle (recordatorio, ella lo ha repetido hoy)
- ENSEÑAR PRIMERO EL CÓDIGO/FICHERO COMPLETO y explicarlo; solo después un comando. No pedirle comandos "a ciegas".
- Un concepto por mensaje; no encadenar un paso nuevo hasta que ella diga que lo entiende; si se pierde, recapitular qué se ha hecho, qué queda y por qué toca.
- Los comandos asumen que está en la carpeta que se indique; decir siempre desde qué carpeta (ya falló `cd` por eso).
- Si cambia contenido suyo: "qué dice ahora → qué propongo → por qué" y esperar OK.
## Dudas abiertas
- ¿Tiene cuenta de Azure? (decide proyecto 3). Historia STAR "discrepé…" y Arriva-combustible: pendientes de Ana.
- Tokens de Ana limitados hasta jue 17 dic 20:00 (Madrid); después pasan a Codex si se acaban.
