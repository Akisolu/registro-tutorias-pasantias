---
name: architecture-decision-records
description: Registra decisiones técnicas en los ADRs existentes del repositorio.
---

- Los ADRs de este repo son `docs/stack.md` (ADR-001) y `docs/schema-adr.md` (ADR-002). No crees `docs/adr/` ni renumeres decisiones existentes.
- Una decisión nueva se documenta primero en `docs/ERS.md` si afecta al alcance y en `docs/stack.md` si afecta a tecnología; el esquema físico sigue siendo `schema.sql`.
- Formato corto: contexto, decisión, consecuencias y alternativas descartadas, con fecha en UTC-04:00.
- Marca lo pendiente como pendiente; no cierres preguntas abiertas ni inventes quién responde.
- No registres decisiones triviales ni métricas no acordadas (RNF-09 y RNF-10).
