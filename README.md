# Kindle-Wetteranzeige Bramsche

`wetter.py` holt die Vorhersage von Open-Meteo und zeichnet ein Graustufenbild
(758×1024, Inhalt im Querformat) für einen Kindle Paperwhite 2.
GitHub Actions erzeugt das Bild dreimal täglich, GitHub Pages stellt es unter
`https://<konto>.github.io/<repo>/wetter.png` bereit.

## Selbst pflegen (direkt hier auf GitHub)

- [tipps.md](tipps.md): Tabelle mit Kleidungs- und Mitnehm-Tipps für den Tag
- [meldung.txt](meldung.txt): Meldungszeile ganz unten auf dem Kindle

Nach dem Speichern entsteht das Bild automatisch neu. Der Kindle zeigt es bei
seiner nächsten Aktualisierung (06:40, 12:40 oder 17:40 Uhr).

Vorschau mit Beispieldaten: `python wetter.py --sample --out vorschau.png`
