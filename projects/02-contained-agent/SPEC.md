# Proyecto 2 · Agente en contenedor con límites y trazas (local, gratis)
Estado: ○ por empezar · 2–3 h en pasos cortos · Coste 0 € · Requiere Docker (Ana lo usó con Docker Desktop en Windows; falta confirmar en WSL).

## Idea
Un "hosted agent" de Foundry es, a grandes rasgos, tu propio código dentro de un contenedor aislado, con identidad propia y trazas (D-5 en DECISIONS.md, verificado en Microsoft Learn, copias 4–13 dic; no confirmado si es GA). Aquí montamos la versión mínima local de esas tres ideas: aislamiento, límites y trazas. NO es Foundry y no se ha desplegado en Azure.

## Piezas
- `agent.py`: agente mínimo SIN modelo real (una función que "decide" una acción simple), para centrarnos en el contenedor. Reutiliza las reglas del proyecto 1 si procede.
- `Dockerfile`: imagen pequeña con usuario sin privilegios (no root).
- Límites al ejecutar: `--memory`, `--cpus`, `--network none`, `--read-only`.
- Trazas: OpenTelemetry (spans) escritas a la consola o a un archivo, sin enviarlas a ningún servicio.

## Pasos (uno por mensaje; primero se ve el fichero completo, luego un comando)
1. Comprobar Docker (`docker --version`).
2. Ver y entender `agent.py`; ejecutarlo SIN Docker.
3. Ver y entender el `Dockerfile`; construir la imagen.
4. Ejecutarlo en contenedor; ver `whoami` (usuario sin privilegios).
5. Añadir límites de memoria y CPU; provocar que se pase y ver qué pasa.
6. Cerrar la red (`--network none`) y comprobar que no sale.
7. Añadir trazas OpenTelemetry y leerlas.
8. README honesto + cómo contarlo.

## Qué podrá decir Ana (honesto)
"He montado en local un agente mínimo en un contenedor con usuario sin privilegios, límites de recursos, sin red y con trazas OpenTelemetry. Lo que he estudiado, pero no desplegado, es el servicio gestionado de Foundry."
