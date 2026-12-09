#!/usr/bin/env python3
"""Erzeugt ein Wetterbild für einen Kindle Paperwhite 2 (758x1024, Graustufen).

Inhalt wird im Querformat (1024x758) gezeichnet und dann gedreht, weil der
Kindle Bilder immer hochkant anzeigt.

Aufruf:  python wetter.py [--sample] [--out docs/wetter.png]
"""
import argparse, json, math, os, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
from PIL import Image, ImageDraw, ImageFont

ORT = "Bramsche"
LAT, LON = 52.4086, 7.9729
TZ = "Europe/Berlin"
W, H = 1024, 758            # Querformat-Zeichenfläche
DREHUNG = 90               # 90 oder 270, je nachdem wie der Kindle hängt

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def f(size, bold=False):
    return ImageFont.truetype(FONT_B if bold else FONT, size)

WOCHENTAG = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
WOCHENTAG_LANG = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
MONAT = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August",
         "September", "Oktober", "November", "Dezember"]

def beschreibung(code):
    return {0: "Klar", 1: "Überwiegend klar", 2: "Teilweise bewölkt", 3: "Bedeckt",
            45: "Nebel", 48: "Reifnebel", 51: "Leichter Niesel", 53: "Niesel",
            55: "Starker Niesel", 56: "Gefrierender Niesel", 57: "Gefrierender Niesel",
            61: "Leichter Regen", 63: "Regen", 65: "Starker Regen",
            66: "Gefrierender Regen", 67: "Gefrierender Regen",
            71: "Leichter Schneefall", 73: "Schneefall", 75: "Starker Schneefall",
            77: "Schneegriesel", 80: "Leichte Schauer", 81: "Schauer",
            82: "Heftige Schauer", 85: "Schneeschauer", 86: "Schneeschauer",
            95: "Gewitter", 96: "Gewitter mit Hagel", 99: "Gewitter mit Hagel"}.get(code, "–")

def symbolart(code):
    if code in (0, 1): return "sonne"
    if code == 2: return "wolke_sonne"
    if code == 3: return "wolke"
    if code in (45, 48): return "nebel"
    if code in (71, 73, 75, 77, 85, 86): return "schnee"
    if code >= 95: return "gewitter"
    return "regen"

# ---------- Symbole ----------
def sonne(d, cx, cy, r, w):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=0, width=w)
    for i in range(8):
        a = i * math.pi / 4
        d.line([cx + math.cos(a) * r * 1.35, cy + math.sin(a) * r * 1.35,
                cx + math.cos(a) * r * 1.8, cy + math.sin(a) * r * 1.8], fill=0, width=w)

def wolke(d, cx, cy, s, w, fill=255):
    # s = Breite/2
    parts = [(-0.55, 0.1, 0.45), (0.0, -0.2, 0.6), (0.55, 0.1, 0.45)]
    for px, py, pr in parts:
        r = pr * s
        d.ellipse([cx + px * s - r, cy + py * s - r, cx + px * s + r, cy + py * s + r], fill=0)
    d.rectangle([cx - s, cy + 0.1 * s, cx + s, cy + 0.55 * s], fill=0)
    inner = w
    for px, py, pr in parts:
        r = pr * s - inner
        d.ellipse([cx + px * s - r, cy + py * s - r, cx + px * s + r, cy + py * s + r], fill=fill)
    d.rectangle([cx - s + inner, cy + 0.1 * s, cx + s - inner, cy + 0.55 * s - inner], fill=fill)

def symbol(img, d, art, cx, cy, s):
    w = max(2, int(s / 12))
    if art == "sonne":
        sonne(d, cx, cy, s * 0.5, w)
    elif art == "wolke_sonne":
        sonne(d, cx + s * 0.35, cy - s * 0.35, s * 0.35, w)
        wolke(d, cx - s * 0.1, cy + s * 0.1, s * 0.75, w)
    elif art == "wolke":
        wolke(d, cx, cy - s * 0.1, s * 0.9, w)
    elif art == "nebel":
        for i in range(4):
            y = cy - s * 0.45 + i * s * 0.3
            d.line([cx - s * 0.8, y, cx + s * 0.8, y], fill=0, width=w)
    else:
        wolke(d, cx, cy - s * 0.35, s * 0.85, w)
        y0 = cy + s * 0.35
        if art == "regen":
            for dx in (-0.45, 0, 0.45):
                d.line([cx + dx * s, y0, cx + dx * s - s * 0.15, y0 + s * 0.4], fill=0, width=w)
        elif art == "schnee":
            for dx in (-0.45, 0, 0.45):
                r = s * 0.09
                d.ellipse([cx + dx * s - r, y0 + s * 0.15 - r, cx + dx * s + r, y0 + s * 0.15 + r], fill=0)
        else:  # gewitter
            p = [(cx + s * 0.1, y0 - s * 0.05), (cx - s * 0.2, y0 + s * 0.3), (cx + s * 0.05, y0 + s * 0.3),
                 (cx - s * 0.15, y0 + s * 0.65)]
            d.line(p, fill=0, width=w)

# ---------- Daten ----------
def lade_daten():
    url = ("https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s"
           "&current=temperature_2m,apparent_temperature,weather_code,wind_speed_10m,relative_humidity_2m"
           "&hourly=temperature_2m,precipitation_probability,weather_code"
           "&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum,precipitation_probability_max,sunrise,sunset"
           "&timezone=%s&forecast_days=6&wind_speed_unit=kmh" % (LAT, LON, TZ.replace("/", "%2F")))
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)

def beispieldaten():
    jetzt = datetime.now(ZoneInfo(TZ)).replace(minute=0, second=0, microsecond=0)
    start = jetzt.replace(hour=0)
    hours = [start.replace(hour=0)]
    from datetime import timedelta
    hours = [start + timedelta(hours=i) for i in range(48)]
    temps = [3 + 4 * math.sin((h.hour - 9) / 24 * 2 * math.pi) for h in hours]
    days = [start + timedelta(days=i) for i in range(6)]
    return {
        "current": {"time": jetzt.isoformat(), "temperature_2m": 5.3, "apparent_temperature": 2.1,
                    "weather_code": 2, "wind_speed_10m": 14.0, "relative_humidity_2m": 86},
        "hourly": {"time": [h.strftime("%Y-%m-%dT%H:%M") for h in hours],
                   "temperature_2m": temps,
                   "precipitation_probability": [max(0, int(60 * math.sin(i / 7))) for i in range(48)],
                   "weather_code": [2] * 48},
        "daily": {"time": [d.strftime("%Y-%m-%d") for d in days],
                  "weather_code": [2, 61, 3, 0, 71, 80],
                  "temperature_2m_max": [7, 8, 6, 4, 1, 5], "temperature_2m_min": [1, 3, 2, -2, -4, 0],
                  "precipitation_sum": [0.2, 6.5, 0.4, 0, 3.1, 2.0],
                  "precipitation_probability_max": [20, 85, 30, 5, 70, 60],
                  "sunrise": [d.strftime("%Y-%m-%dT08:29") for d in days],
                  "sunset": [d.strftime("%Y-%m-%dT16:18") for d in days]},
    }

# ---------- Zeichnen ----------
def zentriert(d, x, y, text, font):
    w = d.textlength(text, font=font)
    d.text((x - w / 2, y), text, font=font, fill=0)

def zeichne(daten):
    img = Image.new("L", (W, H), 255)
    d = ImageDraw.Draw(img)
    jetzt = datetime.now(ZoneInfo(TZ))
    cur, hourly, daily = daten["current"], daten["hourly"], daten["daily"]

    # Kopfzeile
    d.text((30, 20), ORT, font=f(40, True), fill=0)
    datum = "%s, %d. %s" % (WOCHENTAG_LANG[jetzt.weekday()], jetzt.day, MONAT[jetzt.month - 1])
    w = d.textlength(datum, font=f(30))
    d.text((W - 30 - w, 28), datum, font=f(30), fill=0)
    d.line([30, 80, W - 30, 80], fill=0, width=3)

    # Aktuell (links)
    symbol(img, d, symbolart(cur["weather_code"]), 120, 185, 85)
    temp = "%d°" % round(cur["temperature_2m"])
    d.text((230, 95), temp, font=f(130, True), fill=0)
    d.text((235, 250), beschreibung(cur["weather_code"]), font=f(30), fill=0)
    heute_max, heute_min = daily["temperature_2m_max"][0], daily["temperature_2m_min"][0]
    infos = ["Max %d°  /  Min %d°" % (round(heute_max), round(heute_min)),
             "Gefühlt %d°" % round(cur["apparent_temperature"]),
             "Wind %d km/h" % round(cur["wind_speed_10m"]),
             "Feuchte %d %%" % round(cur["relative_humidity_2m"]),
             "Sonne %s – %s" % (daily["sunrise"][0][11:16], daily["sunset"][0][11:16])]
    for i, t in enumerate(infos):
        d.text((560, 105 + i * 38), t, font=f(28), fill=0)

    # Temperaturverlauf nächste 24 h (Mitte)
    gx0, gx1, gy0, gy1 = 70, W - 40, 340, 470
    times = [datetime.fromisoformat(t).replace(tzinfo=ZoneInfo(TZ)) for t in hourly["time"]]
    idx = [i for i, t in enumerate(times) if t >= jetzt.replace(minute=0, second=0, microsecond=0)][:25]
    temps = [hourly["temperature_2m"][i] for i in idx]
    pops = [hourly["precipitation_probability"][i] or 0 for i in idx]
    tmin, tmax = math.floor(min(temps)) - 1, math.ceil(max(temps)) + 1
    def px(k): return gx0 + (gx1 - gx0) * k / (len(idx) - 1)
    def py(t): return gy1 - (gy1 - gy0) * (t - tmin) / (tmax - tmin)
    # Regenwahrscheinlichkeit als graue Balken
    bw = (gx1 - gx0) / (len(idx) - 1) * 0.7
    for k, p in enumerate(pops):
        if p > 0:
            h = (gy1 - gy0) * p / 100
            d.rectangle([px(k) - bw / 2, gy1 - h, px(k) + bw / 2, gy1], fill=200)
    d.line([gx0, gy1, gx1, gy1], fill=0, width=2)
    d.line([(px(k), py(t)) for k, t in enumerate(temps)], fill=0, width=4, joint="curve")
    for k, i in enumerate(idx):
        if times[i].hour % 3 == 0:
            zentriert(d, px(k), gy1 + 8, "%02d" % times[i].hour, f(20))
            zentriert(d, px(k), py(temps[k]) - 30, "%d°" % round(temps[k]), f(20, True))
    d.text((gx0 - 40, gy0 - 45), "Nächste 24 Stunden", font=f(22, True), fill=0)
    d.text((gx0 + 225, gy0 - 43), "(grau: Regenwahrscheinlichkeit)", font=f(18), fill=0)

    d.line([30, 525, W - 30, 525], fill=0, width=3)

    # 5 Tage (unten)
    n = 5
    cw = (W - 60) / n
    for j in range(1, n + 1):
        x = 30 + cw * (j - 1) + cw / 2
        tag = datetime.fromisoformat(daily["time"][j])
        zentriert(d, x, 540, WOCHENTAG[tag.weekday()], f(28, True))
        symbol(img, d, symbolart(daily["weather_code"][j]), x, 620, 42)
        zentriert(d, x, 668, "%d° / %d°" % (round(daily["temperature_2m_max"][j]),
                                           round(daily["temperature_2m_min"][j])), f(28, True))
        zentriert(d, x, 705, "%d %%  %.1f mm" % (daily["precipitation_probability_max"][j] or 0,
                                               daily["precipitation_sum"][j] or 0), f(20))
        if j > 1:
            d.line([30 + cw * (j - 1), 545, 30 + cw * (j - 1), 730], fill=160, width=1)

    stand = "Stand %02d:%02d" % (jetzt.hour, jetzt.minute)
    d.text((W - 30 - d.textlength(stand, font=f(16)), H - 22), stand, font=f(16), fill=0)
    return img.rotate(DREHUNG, expand=True)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="store_true", help="Beispieldaten statt Abruf")
    ap.add_argument("--out", default="docs/wetter.png")
    a = ap.parse_args()
    bild = zeichne(beispieldaten() if a.sample else lade_daten())
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    bild.save(a.out, optimize=True)
    print("gespeichert:", a.out, bild.size)
