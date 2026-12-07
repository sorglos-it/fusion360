# Inserts

Inserts places the receiving holes for heat-set threaded inserts in Autodesk Fusion 360. You choose the maker and
the size once, click the spots, and every spot gets the hole the maker asks for – no table to look up.

| Fact | Value |
| --- | --- |
| Version | 1.0.0.1 |
| Works on | Windows and macOS (manifest: `windows\|mac`) |
| Interface languages | German, English, Spanish, French, Italian |
| Dependencies | none – Python standard library only |
| Licence | MIT |
| Author | Sorglos Thomas Weirich |
| Repository | <https://github.com/sorglos-it/fusion360> |

## Contents

| File | What you find there |
| --- | --- |
| [installation.md](installation.md) | Copying the add-in, first start, removal |
| [usage.md](usage.md) | The dialog step by step, custom sizes and templates |
| [settings.md](settings.md) | The hole tables with their sources, the files the add-in writes |
| [how-it-works.md](how-it-works.md) | How a click becomes a hole feature |
| [troubleshooting.md](troubleshooting.md) | Messages, causes, what to do |
| [development.md](development.md) | Folders, offline test, icon, changing a table |

## Good to know before you start

- The offline test passes. The holes themselves were **not yet created in Fusion** for this documentation.
- Neither Ruthex nor JLC3DP recommends a chamfer. JLC3DP asks for a counterbore for two insert types; the add-in
  makes it.

Other languages: [language list](../index.md)
