# Tipps für Kleidung und Mitnehmsel

Das Wetterbild zeigt jeden Tag bis zu **3 Tipps** für den laufenden Tag.
Zum Ändern hier auf GitHub oben rechts auf den Stift klicken, Tabelle bearbeiten,
unten auf **Commit changes**. Das neue Bild entsteht dann automatisch in ein bis
zwei Minuten, der Kindle holt es bei seiner nächsten Aktualisierung.

## So funktioniert eine Zeile

- **Messgröße**: worauf sich der Tipp bezieht (Liste unten).
- **von / bis**: Der Tipp passt, wenn der Wert *mindestens* „von“ und *kleiner als* „bis“ ist.
  Ein leeres Feld heißt „egal“. Beispiel: von `8`, bis `14` passt bei 8 bis 13,9 Grad.
- **Prio**: 1 = am wichtigsten. Passen mehr als 3 Tipps, gewinnen die kleinsten Zahlen.
- **Tipp**: der Text. Höchstens etwa 70 Zeichen, sonst wird die Schrift kleiner.
  Kein senkrechter Strich `|` im Text.
- **Abwechslung**: Mehrere Zeilen mit gleicher Messgröße und gleichem von/bis sind
  Varianten. Davon wird jeden Tag eine andere gezeigt.

| Messgröße | Bedeutung | Einheit |
|---|---|---|
| max | Höchsttemperatur heute | °C |
| min | Tiefsttemperatur heute | °C |
| gefuehlt | niedrigste gefühlte Temperatur heute | °C |
| regen | Regenwahrscheinlichkeit (höchster Wert des Tages) | % |
| regenmenge | Niederschlag insgesamt | mm |
| schnee | Neuschnee | cm |
| wind | stärkste Windböe | km/h |
| uv | UV-Index (höchster Wert) | 0–11 |
| sonne | Sonnenstunden | Stunden |
| gewitter | 1 = Gewitter erwartet | 0/1 |
| glatteis | 1 = gefrierender Regen/Niesel | 0/1 |

## Die Tabelle

| Prio | Messgröße | von | bis | Tipp |
|---|---|---|---|---|
| 1 | gewitter | 1 | | Gewitter! Golfschläger und Drachen bleiben heute zu Hause. |
| 1 | gewitter | 1 | | Blitz und Donner: Heute ist ein guter Tag für ein Buch auf dem Sofa. |
| 1 | glatteis | 1 | | Blitzeis! Pinguin-Gang üben und Schuhe mit Profil anziehen. |
| 1 | wind | 75 | | Sturm! Alles festhalten, was nicht nach Holland fliegen soll. |
| 1 | regen | 60 | | Regenschirm mitnehmen. Der Himmel über Bramsche hat Kummer. |
| 1 | regen | 60 | | Schirm einpacken, sonst sieht die Frisur gleich aus wie ein Biotop. |
| 1 | regen | 60 | | Regenjacke an. Wasserdicht ist das neue Schick. |
| 3 | regen | 30 | 60 | Knirps in die Tasche. Sicher ist sicher. |
| 3 | regen | 30 | 60 | Vielleicht Regen, vielleicht nicht. Der Knirps fährt mal mit. |
| 2 | schnee | 1 | | Schnee! Winterstiefel an und die Schneeschippe bereitstellen. |
| 2 | max | | 0 | Daunenjacke, Mütze, Schal, Handschuhe. Das volle Programm. |
| 2 | max | | 0 | Dauerfrost: Zwiebellook mit mindestens fünf Schichten. |
| 3 | max | 0 | 8 | Daunenjacke anziehen. Heute ist Kuscheln mit dem Reißverschluss angesagt. |
| 3 | max | 0 | 8 | Winterjacke an und Mütze auf. Die Ohren werden es danken. |
| 3 | max | 8 | 14 | Übergangsjacke reicht. Der Schal darf trotzdem mit. |
| 3 | max | 14 | 20 | Pulli oder leichte Jacke. Klassisches Zwiebelwetter. |
| 3 | max | 20 | 26 | T-Shirt-Wetter! Die Jacke darf ausschlafen. |
| 3 | max | 26 | 30 | Kurze Hose erlaubt. Socken in Sandalen bleiben verboten. |
| 2 | max | 30 | | Hitze! Viel trinken, Schatten suchen, Eis ist heute Medizin. |
| 4 | min | | -2 | Morgens Eiskratzer bereitlegen. Die Autoscheiben sind vereist. |
| 4 | gefuehlt | | -8 | Gefühlt Sibirien: Handschuhe sind heute Pflicht, nicht Kür. |
| 2 | uv | 6 | | Sonnencreme nicht vergessen! Krebsrot ist keine Trendfarbe. |
| 3 | uv | 3 | 6 | Sonnencreme und Sonnenbrille. Die Nase dankt es morgen. |
| 4 | sonne | 6 | | Sonnenbrille einpacken. Heute gibt es Licht satt. |
| 5 | wind | 50 | 75 | Windig! Hut gut festhalten, Frisur ist heute Glückssache. |
