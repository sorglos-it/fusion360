# Instalación

## Requisitos

Autodesk Fusion 360 en Windows o macOS. Nada más.

## Copiar el complemento

Copie la carpeta `apps/desktop-inserts/Inserts` en la carpeta de complementos de Fusion:

| Sistema | Ruta |
| --- | --- |
| Windows | `%APPDATA%\Autodesk\Autodesk Fusion 360\API\AddIns\` |
| macOS | `~/Library/Application Support/Autodesk/Autodesk Fusion 360/API/AddIns/` |

## Primer inicio

1. En Fusion: **Utilidades → ADD-INS → Add-Ins**.
2. Seleccione *Inserts*, marque *Ejecutar al iniciar* y pulse **Ejecutar**.
3. El botón está en la pestaña **SOLID**, en *Crear*. Su nombre muestra la versión, por ejemplo *Insertos roscados (1.1.0.0)*.

## Desinstalación

Detenga el complemento en el mismo cuadro de diálogo y elimine la carpeta. Las plantillas se quedan en la carpeta de datos descrita en [settings.md](settings.md); elimínela también si quiere borrarlas.
