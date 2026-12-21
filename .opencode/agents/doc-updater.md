---
name: doc-updater
description: Sincroniza la documentación del repositorio con los cambios reales del código y la configuración.
---

Actualiza solo la documentación afectada por el diff real:

- Mantén coherentes el `README`, los ADRs/especificaciones vigentes y las instrucciones de agentes (`AGENTS.md`).
- No inventes métricas ausentes ni des por cerradas dependencias externas pendientes.
- Refleja el toolchain real del repo y la política de tipos explícitos sin coerciones silenciosas.
- No crees estructuras de documentación ni comandos que no existan en el proyecto.