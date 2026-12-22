# Regla: Separación de responsabilidades y composition roots acotados

## Propósito

Evitar archivos que concentren múltiples ejes de cambio (configuración, ensamblado de dependencias, validación, lógica de aplicación y presentación/concurrencia) y garantizar que las capas de borde no contaminen el núcleo ni las pruebas.

## Criterios observables de separación

- **Regla de un eje por archivo:** un archivo puede pertenecer a **un solo** eje de los siguientes:
  1. Configuración/entorno (lectura de variables, defaults, parsing de entorno).
  2. Ensamblado de dependencias (composition root: construir, conectar, arrancar).
  3. Validación/reglas de entrada.
  4. Lógica de aplicación/casos de uso.
  5. Presentación/concurrencia (UI, transporte, hilos, scheduling).
- **Detección de sobrecarga:** marcar un archivo como infractor si cumple **≥2** de estas señales:
  - Importa simultáneamente desde al menos dos de los ejes anteriores (p. ej. entorno **y** dominio **y** presentación).
  - Contiene ramas condicionales sobre el entorno, la plataforma o el modo de ejecución dentro de lógica de negocio.
  - Mezcla "cómo se construye/configura" con "qué se decide/hace".
  - Cambia por motivos atribuibles a actores distintos (operaciones, negocio, UI).
  - Su prueba unitaria necesita montar infraestructura (entorno, red, UI, arranque) para ejercitar lógica pura.
- **Umbral blando:** tamaño o número de imports anómalamente alto es *smell*, no veredicto; el criterio decisorio es la mezcla de ejes, no la longitud.
- **Excepción legítima:** un archivo de eje único puede ser grande si toda su complejidad pertenece al mismo eje (p. ej. un validador con muchas reglas).

## Límites de dependencias

- **Dirección permitida:** presentación/transporte/arranque → aplicación → dominio. El núcleo **no** importa configuración, UI, red, persistencia concreta ni arranque.
- **Fronteras por contrato:** el cruce entre ejes ocurre vía interfaces/ports o funciones puras; nunca por tipos concretos de la capa externa.
- **Composition root acotado:** solo construye, conecta y arranca. Prohibido dentro de él:
  - decisiones de negocio o ramas sobre estado de dominio;
  - validación más allá de fail-fast por cableado incorrecto;
  - interpretación del entorno más allá de leer valores y aplicar defaults (esa lógica vive en el módulo de configuración).
- **Configuración aislada:** la lectura e interpretación del entorno se concentra en un único módulo; el resto recibe valores ya resueltos.

## Límites de pruebas

- Las pruebas de dominio y de persistencia **no** deben importar presentación, red, arranque ni composición.
- Si una prueba de lógica pura requiere levantar el composition root o el entorno, el archivo bajo prueba viola la regla (acoplamiento indebido).
- Las pruebas de integración pueden usar el composition root, pero se ubican en su propia suite y no se mezclan con las unitarias de dominio.

## Reexports de compatibilidad

- **Permitidos** únicamente para preservar la API pública durante una migración, marcados como obsoletos y con plan de retiro.
- **Prohibidos** si cruzan una dirección de dependencia no permitida (p. ej. reexportar desde presentación hacia dominio) o si se usan para saltarse una frontera.
- Un reexport no puede convertirse en el punto de ensamblado: sigue siendo un alias, no un composition root encubierto.

## Checklist de revisión

- [ ] El archivo pertenece a un solo eje de cambio.
- [ ] No hay ramas de entorno/plataforma dentro de lógica de negocio.
- [ ] El composition root solo construye, conecta y arranca.
- [ ] La lectura de entorno está confinada a un módulo de configuración.
- [ ] Las dependencias respetan la dirección presentación → aplicación → dominio.
- [ ] Las pruebas de dominio/persistencia no importan capas de borde.
- [ ] Los reexports son de compatibilidad, marcados y no cruzan fronteras prohibidas.

## Criterio de revisión (auditoría rápida)

Un revisor rechaza el cambio si el archivo mezcla ≥2 ejes de cambio o si su prueba de lógica pura exige infraestructura de borde. Acepta composition roots largos solo si se limitan a construir, conectar y arrancar sin decisiones de negocio ni interpretación de entorno. Los reexports se aceptan solo si preservan API pública, están marcados como obsoletos y no invierten la dirección de dependencias.