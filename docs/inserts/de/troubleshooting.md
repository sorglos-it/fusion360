# Fehlerbehebung

| Meldung oder Symptom | Ursache | Was tun |
| --- | --- | --- |
| OK bleibt grau | kein Punkt, unmögliche Bohrung oder eine Ecke ohne Fläche | Auswahl und eigene Werte prüfen |
| Ein Konstruktionspunkt oder eine Ecke braucht eine ebene Fläche | der Punkt allein sagt nicht, welche Fläche gebohrt wird | eine **Fläche** wählen |
| Bitte einen Namen für die Vorlage eingeben | *Als Vorlage speichern* mit leerem Namen | zuerst einen Namen eintippen |
| Bohrungen zeigen aus dem Bauteil | die Skizzennormale zeigt in die andere Richtung | **Richtung umkehren** ankreuzen |
| Keine Bohrung in einem Körper einer anderen Komponente | Bohrungen gehen in die aktive Komponente | zuerst diese Komponente aktivieren |
| Kein passendes Toolbar-Panel gefunden | die SOLID-Panels liegen in dieser Fusion-Version anders | mit der Fusion-Version melden |

## Bekannte Grenzen

- Noch nicht in Fusion selbst getestet: Erzeugen der Bohrung, Senkung, Umkehren und der Proxy-Fall (Körper in Vorkommen).
- Der Bohrungsboden ist flach (Spitzenwinkel 180°).
