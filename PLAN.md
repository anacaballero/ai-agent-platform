# PLAN · actualizado 16 dic 2026
Meta: el 22 dic poder decir "lo he montado yo" en tres temas que pidió Björn. Un mini-proyecto de 2–3 h POR tema, gratis.

| # | Tema | Proyecto (gratis) | Responde a | Estado |
|---|---|---|---|---|
| 1 | Gobernanza de IA | Registro de sus agentes (dueño, alcance, modelo, coste, riesgo, cuándo aprueba una persona) + script que aplica las reglas y guarda un log. En local. | "Quién puede hacer qué, quién responde si falla, cómo se demuestra" | ◐ en curso: R1–R4, log y registro hechos; tests escritos pero sin ejecutar por Ana; falta README |
| 2 | Hosted agents / Foundry | Agente mínimo en contenedor Docker: usuario sin privilegios, límite CPU/memoria, salida de red restringida, trazas OpenTelemetry a visor local. Opcional: ejecutarlo con Microsoft Agent Framework (abierto). | Foundry hosted agents = contenedor aislado + identidad + trazas | ● hecho: usuario sin privilegios, memoria, sin red, solo lectura, CPU (sin medir) y trazas; README y notas escritos (pendiente revisión de Ana) |
| 3 | Landing zones | Partes gratis de Azure (grupos de gestión, 2–3 Azure Policy, RBAC, grupos de recursos, VNet con subredes; sin firewall/VPN/Bastion) o AWS Organizations + SCP; y leer el repo oficial del acelerador de landing zones (Azure/ALZ) para contar qué crea la versión completa. | Plataforma pone reglas, cada carga aterriza dentro | ● hecho en Azure real 19 dic: grupos de gestión + 2 policies probadas (sin firewall/VPN/Bastion). Pendiente: que Ana lo cuente |

Otros pendientes (no son proyectos):
- [ ] Historia STAR "discrepé y mantuve mi criterio" (solo la aporta Ana).
- [ ] Confirmar Arriva-combustible ("ahorró más de lo previsto").
- [ ] Simulacro STAR con el agente haciendo de Björn.
- [ ] Ensayar en voz alta las respuestas en sueco (las de las fichas son borrador).
- [x] Cuenta Azure: pay-as-you-go (no elegible a gratuita), budget 1 SEK (19 dic).

Cómo se dirá en la entrevista (honesto): "He montado la estructura de landing zone y un agente con flujo en código en local; el despliegue gestionado de Foundry lo he estudiado pero no desplegado."
