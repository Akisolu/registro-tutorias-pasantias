---
name: minimal-change
description: Aplica la escalera de cambio mínimo al escribir o modificar código; elige el peldaño más pequeño que resuelve de verdad y rechaza tanto el relleno como los parches a medias.
---

# Cambio mínimo en la práctica

La regla permanente está en `rules/common/coding-style.md`: recorre la escalera y detente en el primer peldaño que resuelve el problema. Esta skill solo se carga cuando la tarea es código y convierte esa regla en protocolo de entrega.

Dos fallos, una disciplina: el cambio a medias resuelve en apariencia y deja un borde roto; el cambio sobreingenierizado resuelve el caso y tres futuros imaginarios con el triple de diff. La escalera existe para matar ambos con el mismo movimiento: el cambio más pequeño que funciona completo.

## Cómo elegir el peldaño

1. Reformula la petición como resultado observable: qué cambia, para quién.
2. Empieza en el peldaño 1 y sube solo con evidencia: nombra por qué falla cada peldaño inferior.
3. Anuncia el peldaño elegido en una línea cuando la decisión no sea obvia.
4. Si a mitad descubres que el peldaño era equivocado, detente y vuelve a anunciarlo; no amplíes el alcance en silencio.

## Contrato de entrega

- Sin stubs entregados como terminados: ni cuerpos vacíos, ni `TODO` que haga de lógica, ni intenciones comentadas. Si algo queda fuera de alcance, dilo en el resumen.
- El diff está dimensionado al problema: cada línea cambiada se remite al resultado previsto. Los retoques de paso van en otro cambio.
- No falta nada del suelo: manejo de errores, validación en fronteras, pruebas del comportamiento cambiado, limpieza de recursos e invariantes documentados.
- Se quita peso muerto, no se añade: sin parámetros especulativos, sin configuración para futuros que nadie pidió.
- Terminado significa verificado: di cómo se comprobó (comando, salida, reproducción), no que «debería funcionar».

## Modos

- **Estricto** (por defecto en rutas de producción, bibliotecas compartidas e instaladores): protocolo completo, anuncio obligatorio y contrato revisado punto por punto.
- **Ligero** (prototipos, pruebas rápidas, scripts desechables): la escalera sigue guiando la elección y el suelo se mantiene íntegro; el anuncio es opcional y el artefacto se etiqueta como prototipo.

En caso de duda, pregunta o usa el modo estricto.

## Ejemplos

- **Borrar antes que parchear (peldaño 2):** una opción que nadie activa se comporta mal desde hace seis versiones. La solución no es envolverla en `try/except`, sino eliminar la opción y su rama, y añadir la prueba que verifica que las demás siguen funcionando.
- **Causa raíz antes que síntoma (peldaño 3):** un cuadro muestra datos viejos después de medianoche. No es recargar periódicamente: es corregir la comparación en el límite de fecha y fijar la prueba en ese límite.
- **Costura existente antes que maquinaria nueva (peldaño 5):** una pantalla necesita una operación más. No es montar un segundo enrutador: es registrar la operación en el despachador que ya existe.

## Anti-patrones

| Señal | Fallo | Respuesta de la escalera |
|---|---|---|
| Cuerpo vacío o `TODO` como lógica | cambio a medias | Implementa o declara explícitamente fuera de alcance |
| Error tragado para pasar pruebas | cambio a medias | Maneja el error; su camino también es parte de la tarea |
| Parche del síntoma sobre la causa | cambio a medias | Baja al peldaño 3, a la causa real |
| Capa nueva con un solo llamador | sobreingeniería | Peldaño 5: extiende la costura existente |
| Interruptor de configuración para un futuro imaginado | sobreingeniería | YAGNI; bórralo |
| Reescritura donde bastaba una edición | sobreingeniería | Vuelve a recorrer la escalera desde el peldaño 1 |
