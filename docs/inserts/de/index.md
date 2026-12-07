# Gewindeeinsätze

Gewindeeinsätze setzt in Autodesk Fusion 360 die Aufnahmebohrungen für Einschmelz-Gewindeeinsätze. Hersteller und Größe werden einmal gewählt, dann werden die Stellen angeklickt, und jede Stelle bekommt die Bohrung, die der Hersteller verlangt – ohne Tabelle zum Nachschlagen.

| Angabe | Wert |
| --- | --- |
| Version | 1.0.0.1 |
| Läuft unter | Windows und macOS (Manifest: `windows\|mac`) |
| Oberflächensprachen | Deutsch, Englisch, Spanisch, Französisch, Italienisch |
| Abhängigkeiten | keine – nur die Python-Standardbibliothek |
| Lizenz | MIT |
| Autor | Sorglos Thomas Weirich |
| Repository | <https://github.com/sorglos-it/fusion360> |

## Inhalt

| Datei | Was dort steht |
| --- | --- |
| [installation.md](installation.md) | Add-in kopieren, erster Start, Entfernen |
| [usage.md](usage.md) | Der Dialog Schritt für Schritt, eigene Größen und Vorlagen |
| [settings.md](settings.md) | Die Bohrungstabellen mit Quellen, die Dateien, die das Add-in schreibt |
| [how-it-works.md](how-it-works.md) | Wie aus einem Klick ein Bohrungs-Feature wird |
| [troubleshooting.md](troubleshooting.md) | Meldungen, Ursachen, was zu tun ist |
| [development.md](development.md) | Ordner, Offline-Test, Symbol, Tabelle ändern |

## Gut zu wissen vor dem Start

- Der Offline-Test läuft durch. Die Bohrungen selbst wurden für diese Dokumentation **noch nicht in Fusion erzeugt**.
- Weder Ruthex noch JLC3DP empfiehlt eine Fase. JLC3DP verlangt für zwei Einsatztypen eine Senkung; das Add-in erzeugt sie.

Andere Sprachen: [Sprachliste](../index.md)
