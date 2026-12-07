# Funktionsweise

## Dateien

| Datei | Aufgabe |
| --- | --- |
| `Inserts.py` | Dialog, Vorschau, Erzeugen der Bohrungen |
| `inserts_data.py` | Bohrungstabellen, Vorlagen, letzte Auswahl – ohne Fusion-Import, offline testbar |
| `inserts_core.py` | gemeinsame Technik aus der Vorlage: Sprachen, Handler, Symbolleisten-Schaltfläche |

## Vom Klick zur Bohrung

1. Jedes gewählte Objekt wird mit der Stelle gelesen, an der es angeklickt wurde.
2. Skizzenpunkte und Kreismittelpunkte setzen die Bohrung mit `setPositionBySketchPoint`. Eine Fläche nutzt die angeklickte Stelle,
   Konstruktionspunkte und Ecken nutzen die gewählte Fläche, beide mit `setPositionByPoint`.
3. Mit Senkung ist die Bohrung eine Senkbohrung, sonst eine einfache Bohrung; die Tiefe ist eine Abstands-Ausdehnung.
4. Jede Stelle wird ein eigenes Bohrungs-Feature in der aktiven Komponente.

## Prüfungen

Die Schaltfläche OK bleibt grau, solange die Bohrung unmöglich ist (Durchmesser oder Tiefe 0, Senkung schmaler als die Bohrung oder
tiefer als sie), kein Punkt gewählt ist oder ein Konstruktionspunkt oder eine Ecke keine Fläche hat.
