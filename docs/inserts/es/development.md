# Desarrollo

## Carpetas

| Ruta | Contenido |
| --- | --- |
| `apps/desktop-inserts/Inserts` | el complemento tal como se copia en Fusion |
| `apps/desktop-inserts/tests/test_inserts.py` | prueba sin conexión |
| `tools/inserts/` | reenviador de pruebas y script del icono |
| `docs/inserts/` | esta documentación |

## Prueba sin conexión

```powershell
python tools/inserts/test_inserts.py
```

Ejecuta la comprobación de la plantilla base (manifiesto, importación, cinco archivos de idioma, iconos) y después comprueba las tablas, el archivo de plantillas
y las reglas de selección de puntos.

## Icono

```powershell
python tools/inserts/make_icon.py
```

## Cambiar una tabla

Edite `RUTHEX` o `JLC3DP` en `inserts_data.py`, mantenga al día el comentario de la fuente sobre la tabla y ejecute la prueba.
No introduzca ningún valor que el fabricante no publique.
