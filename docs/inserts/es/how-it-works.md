# Cómo funciona

## Archivos

| Archivo | Función |
| --- | --- |
| `Inserts.py` | cuadro de diálogo, vista previa, creación de agujeros |
| `inserts_data.py` | tablas de agujeros, plantillas, última elección – sin importar Fusion, se puede probar sin conexión |
| `inserts_core.py` | mecanismo común de la plantilla base: idiomas, controladores, botón de la barra de herramientas |

## Del clic al agujero

1. Cada elemento seleccionado se lee junto con el punto en el que se hizo clic.
2. Los puntos de croquis y los centros de círculo sitúan el agujero con `setPositionBySketchPoint`. Una cara usa el punto en el que se hizo clic,
   los puntos de construcción y las esquinas usan la cara elegida, ambos con `setPositionByPoint`.
3. Con avellanado el agujero es un agujero avellanado; si no, un agujero simple; la profundidad es una extensión por distancia.
4. Cada punto se convierte en una operación de agujero propia en el componente activo.

## Comprobaciones

El botón OK permanece gris mientras el agujero sea imposible (diámetro o profundidad 0, avellanado más estrecho que el agujero o
más profundo que él), no haya ningún punto seleccionado, o un punto de construcción o una esquina no tenga cara.
