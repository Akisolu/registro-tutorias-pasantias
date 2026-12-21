# Pruebas pragmáticas

- Prioriza pruebas deterministas sobre contratos, normalización, validadores explícitos y repositorios con bases temporales o en memoria.
- No impongas porcentajes fijos de cobertura ni ceremonias rígidas que frenen cambios acotados.
- Cubre explícitamente casos límite: contención/bloqueos de escritura, banderas explícitas (`0`/`1` o equivalentes), valores opcionales/condicionales y lectura de fuentes externas.