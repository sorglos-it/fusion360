# Uso

## Crear agujeros

1. Pulse **Insertos roscados** en la pestaña SOLID.
2. Elija el **Fabricante**: Ruthex, JLC3DP o Personalizado.
3. Elija el **Tamaño**. El cuadro *Agujero* muestra diámetro, profundidad, avellanado y pared mínima según la tabla.
4. Haga clic en los puntos en **Puntos**. Se pueden elegir varios a la vez. Se aceptan:
   - puntos de croquis y círculos de croquis (se usa el centro),
   - un punto sobre una cara plana (el agujero va exactamente donde hizo clic).
5. **Invertir dirección** da la vuelta a los agujeros si salen por el lado equivocado; no hay vista previa.
6. Pulse **OK**. Cada punto se convierte en una operación de agujero propia en la línea de tiempo.

Los puntos seleccionados antes de pulsar el botón se conservan.

## Tamaños personalizados y plantillas

1. Elija el fabricante **Personalizado**. Aparecen los campos de diámetro, profundidad y avellanado.
2. Un diámetro de avellanado de 0 significa sin avellanado.
3. Escriba un **Nombre de la plantilla** y pulse **Guardar como plantilla**. La plantilla aparece ahora en *Tamaño*.
4. Al elegir una plantilla se rellenan los campos; para actualizarla, cambie los valores y guárdela con el mismo nombre.

## Tuercas y tornillos

Bajo *Fabricante / norma* hay además cinco piezas normalizadas. Cada punto recibe un bolsillo y un taladro pasante
a través de toda la pieza (ISO 273, medio).

| Elección | Qué se corta |
| --- | --- |
| Agujero pasante | agujero simple, diámetro = paso (ISO 273 medio) + holgura (por defecto 0), pasante o hasta una profundidad |
| Tuerca hexagonal ISO 4032 | bolsillo hexagonal, profundidad = altura de la tuerca + holgura |
| Tuerca autoblocante DIN 985 | alojamiento hexagonal, profundidad = altura total con anillo de nailon + holgura |
| Tuerca cuadrada DIN 562 | bolsillo cuadrado, profundidad = altura de la tuerca + holgura |
| Tornillo avellanado ISO 10642 | avellanado de 90°, diámetro = cabeza + 2 × holgura |
| Tornillo de cabeza cilíndrica ISO 4762 | abocardado para la cabeza, cabeza + holgura |
| Tornillo de cabeza abombada ISO 7380 | abocardado para la cabeza, cabeza + holgura |

- Con **Pasante** desactivado aparece el campo *Profundidad del agujero* para un agujero ciego de esa profundidad.
- La **Holgura** (por defecto 0.2 mm) se suma a cada lado del bolsillo para que las piezas impresas encajen. No procede de una norma.
- La **Rotación** gira el bolsillo de la tuerca; con 0° un lado queda a lo largo del eje x del boceto.

## Qué se recuerda

El fabricante, el tamaño, los valores personalizados e *Invertir dirección* del último OK se conservan, también tras reiniciar Fusion.
