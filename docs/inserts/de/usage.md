# Bedienung

## Bohrungen setzen

1. Auf dem Reiter SOLID **Gewindeeinsätze** drücken.
2. Den **Hersteller** wählen: Ruthex, JLC3DP oder Benutzerdefiniert.
3. Die **Größe** wählen. Das Feld *Bohrung* zeigt Durchmesser, Tiefe, Senkung und Mindestwand aus der Tabelle.
4. Unter **Punkte** die Stellen anklicken. Mehrere auf einmal sind möglich. Angenommen werden:
   - Skizzenpunkte und Skizzenkreise (der Mittelpunkt zählt),
   - eine Stelle auf einer ebenen Fläche (die Bohrung sitzt genau dort, wo geklickt wurde).
5. **Richtung umkehren** dreht die Bohrungen um, wenn sie auf der falschen Seite entstehen; eine Vorschau gibt es nicht.
6. **OK** drücken. Jede Stelle wird ein eigenes Bohrungs-Feature in der Zeitleiste.

Punkte, die vor dem Drücken der Schaltfläche gewählt waren, werden übernommen.

## Eigene Größen und Vorlagen

1. Den Hersteller **Benutzerdefiniert** wählen. Die Felder für Durchmesser, Tiefe und Senkung erscheinen.
2. Senkungsdurchmesser 0 heißt: keine Senkung.
3. Einen **Namen der Vorlage** eingeben und **Als Vorlage speichern** drücken. Die Vorlage erscheint jetzt unter *Größe*.
4. Wer eine Vorlage wählt, füllt die Felder damit. Zum Ändern die Werte anpassen und unter demselben Namen speichern.

## Muttern und Schrauben

Unter *Hersteller / Norm* gibt es außerdem fünf Normteile. Jede Stelle bekommt eine Tasche und eine Durchgangsbohrung
durch das ganze Bauteil (ISO 273, mittel).

| Auswahl | Was ausgeschnitten wird |
| --- | --- |
| Bohrung | einfache Bohrung, Durchmesser = Durchgangsloch (ISO 273 mittel) + Spiel (Standard 0), durch alles oder bis zu einer Tiefe |
| Sechskantmutter ISO 4032 | Sechskanttasche, Tiefe = Mutterhöhe + Spiel |
| Sicherungsmutter DIN 985 | Sechskant-Tasche, Tiefe = Gesamthöhe mit Kunststoffring + Spiel |
| Vierkantmutter DIN 562 | Vierkanttasche, Tiefe = Mutterhöhe + Spiel |
| Senkkopfschraube ISO 10642 | 90°-Senkung, Durchmesser = Kopf + 2 × Spiel |
| Zylinderkopfschraube ISO 4762 | Senkung für den Kopf, Kopf + Spiel |
| Linsenkopfschraube ISO 7380 | Senkung für den Kopf, Kopf + Spiel |

- Ist **Durch alles** aus, erscheint das Feld *Lochtiefe* für ein Sackloch dieser Tiefe.
- **Spiel** (Standard 0.2 mm) wird auf jeder Seite der Tasche zugegeben, damit gedruckte Teile passen. Es stammt nicht aus einer Norm.
- **Drehung** dreht die Muttertasche; bei 0° liegt eine Fläche entlang der x-Achse der Skizze.

## Was gemerkt wird

Hersteller, Größe, die eigenen Werte und *Richtung umkehren* vom letzten OK bleiben erhalten, auch nach einem Neustart von Fusion.
