# Cómo contar el proyecto 1 (borrador para Ana; privado, no es para el README público)
Reglas: honesto, 1–2 min, sin "producción", sin atribuir la fórmula a Microsoft. Borrador tuyo para ajustar con tus palabras.

**Si Björn pregunta "¿qué es gobernanza de agentes para ti?"**
"Tres preguntas con respuesta escrita: quién puede hacer qué, quién responde si falla y cómo se demuestra. Lo practiqué con un ejercicio pequeño en local."

**El ejemplo (primero lo concreto):** "Hice un registro de tres agentes de ejemplo, cada uno con dueño, acciones permitidas, presupuesto diario y un nivel de riesgo. Un script revisa cada petición: si el agente no existe o pide algo fuera de su alcance, la rechaza; si se pasa del presupuesto, la rechaza; y si el riesgo es alto, pide que lo apruebe una persona. Cada decisión queda en un log."

**La idea detrás:** "Lo que debe cumplirse va en código y datos revisables; el modelo solo interpreta."

**Límites que puedes decir:** es un ejercicio, no está en producción; no tiene autenticación real ni aprobación humana implementada; la escala de riesgo es una convención mía, no de un estándar.

**Preguntas que puedes devolverle:** "¿Cómo se fija el riesgo de un agente en vuestros proyectos y quién lo aprueba?"
