# Cómo contar el proyecto 2 (borrador para Ana; privado, no es para el README público)
Reglas: honesto, 1–2 min, sin "producción", sin decir que has desplegado en Foundry o Azure.

**Si Björn pregunta por hosted agents:**
"Según la documentación de Microsoft que leí, un hosted agent es tu código dentro de un contenedor aislado, con identidad propia y trazas. Para entender la mecánica lo reproduje en pequeño en local con Docker; el servicio gestionado de Foundry lo he estudiado pero no desplegado."

**El ejemplo (primero lo concreto):**
"Metí un agente mínimo, sin modelo, en un contenedor. Lo probé con cuatro barandillas y cada una con su antes y después: corre como usuario sin privilegios en vez de root; si pide más memoria de la permitida, el sistema lo corta; sin red no puede llamar a internet; y con el disco en solo lectura no puede escribir. Además cada paso genera una traza con OpenTelemetry, con tiempos y datos, así que se ve dónde pasó qué."

**La idea detrás:** "Lo que debe cumplirse lo impone la plataforma alrededor del agente, no el modelo."

**Límites que puedes decir:** el agente es de juguete; no hay identidad ni cloud; las trazas se imprimen, no van a un visor tipo Application Insights; el límite de CPU lo puse pero no medí su efecto.

**Pregunta que puedes devolverle:** "¿Qué límites y qué visibilidad exigís por defecto a un agente antes de ponerlo con un cliente?"

**Conexión con el proyecto 1:** el registro y el portero deciden quién puede hacer qué; la caja limita lo que puede hacer físicamente aunque decida mal; las trazas y el log permiten demostrarlo.
