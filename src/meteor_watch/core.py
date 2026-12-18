"""Core of ARA 1402 Meteor Shower Watch.

Catalog of the major annual meteor showers (radiant, peak, ZHR, active
window) plus a viewing planner: given a date, a latitude and an optional
Moon illumination, estimate how many meteors per hour a typical observer
might actually see and when/where to look.

The estimate is deliberately transparent: ideal ZHR x activity factor
(distance from peak inside the active window) x radiant-altitude factor
(from latitude and radiant declination) x Moon factor x 0.6 typical
observer factor. ZHR assumes a radiant at the zenith under a pristine
magnitude-6.5 sky, so real skies always deliver less.
"""
import math
from datetime import date, timedelta

# name / radiant constellation are given in the three interface languages.
SHOWERS = [
    {"id": "quadrantids", "name": {"en": "Quadrantids", "pt": "Quadrântidas", "es": "Cuadrántidas"},
     "radiant": {"en": "Boötes", "pt": "Boieiro", "es": "Boyero"},
     "ra_hours": 15.33, "dec_deg": 49, "peak": (1, 3), "active": ((12, 28), (1, 12)),
     "zhr": 110, "velocity_km_s": 41, "parent": "2003 EH1 (asteroid)"},
    {"id": "lyrids", "name": {"en": "Lyrids", "pt": "Líridas", "es": "Líridas"},
     "radiant": {"en": "Lyra", "pt": "Lira", "es": "Lira"},
     "ra_hours": 18.07, "dec_deg": 34, "peak": (4, 22), "active": ((4, 14), (4, 30)),
     "zhr": 18, "velocity_km_s": 49, "parent": "C/1861 G1 Thatcher"},
    {"id": "eta_aquariids", "name": {"en": "Eta Aquariids", "pt": "Eta Aquáridas", "es": "Eta Acuáridas"},
     "radiant": {"en": "Aquarius", "pt": "Aquário", "es": "Acuario"},
     "ra_hours": 22.53, "dec_deg": -1, "peak": (5, 6), "active": ((4, 19), (5, 28)),
     "zhr": 50, "velocity_km_s": 66, "parent": "1P/Halley"},
    {"id": "perseids", "name": {"en": "Perseids", "pt": "Perseidas", "es": "Perseidas"},
     "radiant": {"en": "Perseus", "pt": "Perseu", "es": "Perseo"},
     "ra_hours": 3.07, "dec_deg": 58, "peak": (8, 13), "active": ((7, 17), (8, 24)),
     "zhr": 100, "velocity_km_s": 59, "parent": "109P/Swift-Tuttle"},
    {"id": "orionids", "name": {"en": "Orionids", "pt": "Oriônidas", "es": "Oriónidas"},
     "radiant": {"en": "Orion", "pt": "Órion", "es": "Orión"},
     "ra_hours": 6.33, "dec_deg": 16, "peak": (10, 21), "active": ((10, 2), (11, 7)),
     "zhr": 20, "velocity_km_s": 66, "parent": "1P/Halley"},
    {"id": "leonids", "name": {"en": "Leonids", "pt": "Leônidas", "es": "Leónidas"},
     "radiant": {"en": "Leo", "pt": "Leão", "es": "Leo"},
     "ra_hours": 10.13, "dec_deg": 22, "peak": (11, 17), "active": ((11, 6), (11, 30)),
     "zhr": 15, "velocity_km_s": 71, "parent": "55P/Tempel-Tuttle"},
    {"id": "geminids", "name": {"en": "Geminids", "pt": "Gemínidas", "es": "Gemínidas"},
     "radiant": {"en": "Gemini", "pt": "Gêmeos", "es": "Géminis"},
     "ra_hours": 7.47, "dec_deg": 33, "peak": (12, 14), "active": ((12, 4), (12, 20)),
     "zhr": 150, "velocity_km_s": 35, "parent": "3200 Phaethon (asteroid)"},
    {"id": "ursids", "name": {"en": "Ursids", "pt": "Úrsidas", "es": "Úrsidas"},
     "radiant": {"en": "Ursa Minor", "pt": "Ursa Menor", "es": "Osa Menor"},
     "ra_hours": 14.47, "dec_deg": 76, "peak": (12, 22), "active": ((12, 17), (12, 26)),
     "zhr": 10, "velocity_km_s": 33, "parent": "8P/Tuttle"},
]

OBSERVER_FACTOR = 0.6  # typical eyes/sky vs. the ideal ZHR definition


def _md(year, md):
    return date(year, md[0], md[1])


def window_days(shower):
    (sm, sd), (em, ed) = shower["active"]
    start = date(2025, sm, sd)
    end = date(2026 if (em, ed) < (sm, sd) else 2025, em, ed)
    return (end - start).days + 1


def is_active(shower, day):
    (sm, sd), (em, ed) = shower["active"]
    md = (day.month, day.day)
    if (sm, sd) <= (em, ed):
        return (sm, sd) <= md <= (em, ed)
    return md >= (sm, sd) or md <= (em, ed)  # window wraps the new year


def nearest_peak(shower, day):
    """Signed days to the closest peak occurrence (negative = just passed)."""
    cands = [_md(y, shower["peak"]) for y in (day.year - 1, day.year, day.year + 1)]
    best = min(cands, key=lambda p: abs((p - day).days))
    return best, (best - day).days


def next_peak(shower, day):
    cands = [_md(y, shower["peak"]) for y in (day.year, day.year + 1)]
    nxt = min(p for p in cands if p >= day)
    return nxt, (nxt - day).days


def activity_factor(shower, day):
    """0 outside the active window; Gaussian falloff from the peak inside."""
    if not is_active(shower, day):
        return 0.0
    _, signed = nearest_peak(shower, day)
    sigma = max(2.0, window_days(shower) / 8.0)
    return round(math.exp(-0.5 * (signed / sigma) ** 2), 4)


def radiant_max_altitude_deg(shower, latitude):
    """Altitude of the radiant at culmination for this latitude."""
    return round(90.0 - abs(latitude - shower["dec_deg"]), 1)


def radiant_factor(shower, latitude):
    alt = radiant_max_altitude_deg(shower, latitude)
    if alt <= 0:
        return 0.0
    return round(max(0.05, math.sin(math.radians(alt))), 4)


def moon_factor(illumination):
    """Full Moon washes out faint meteors: keep 25% at illumination 1."""
    return round(1.0 - 0.75 * illumination, 4)


def rating(visible_per_hour):
    if visible_per_hour >= 40:
        return "excellent"
    if visible_per_hour >= 15:
        return "good"
    if visible_per_hour >= 5:
        return "fair"
    if visible_per_hour > 0:
        return "low"
    return "inactive"


def viewing_window(shower, latitude):
    if shower["dec_deg"] >= 50 and latitude > 0:
        return "evening_onwards"   # far-north radiant is up most of the night
    if shower["dec_deg"] <= 0 and latitude > 20:
        return "pre_dawn"          # equatorial/southern radiant rises late
    return "after_midnight"


def culmination_direction(shower, latitude):
    """Compass side where the radiant culminates from this latitude."""
    if abs(latitude - shower["dec_deg"]) < 5:
        return "overhead"
    return "north" if shower["dec_deg"] > latitude else "south"


def evaluate(shower, day, latitude, illumination):
    peak_date, signed = nearest_peak(shower, day)
    nxt_date, days_to = next_peak(shower, day)
    act = activity_factor(shower, day)
    rad = radiant_factor(shower, latitude)
    moon = moon_factor(illumination)
    visible = round(shower["zhr"] * act * rad * moon * OBSERVER_FACTOR, 1)
    (sm, sd), (em, ed) = shower["active"]
    return {
        "id": shower["id"], "name": shower["name"], "radiant": shower["radiant"],
        "ra_hours": shower["ra_hours"], "dec_deg": shower["dec_deg"],
        "peak": "%02d-%02d" % shower["peak"],
        "active_window": "%02d-%02d/%02d-%02d" % (sm, sd, em, ed),
        "zhr": shower["zhr"], "velocity_km_s": shower["velocity_km_s"],
        "parent": shower["parent"],
        "active_today": is_active(shower, day),
        "days_to_peak": days_to, "next_peak_date": nxt_date.isoformat(),
        "days_from_nearest_peak": -signed,
        "activity_factor": act,
        "radiant_max_altitude_deg": radiant_max_altitude_deg(shower, latitude),
        "radiant_factor": rad, "moon_factor": moon,
        "estimated_visible_per_hour": visible,
        "rating": rating(visible),
        "viewing_window": viewing_window(shower, latitude),
        "direction": culmination_direction(shower, latitude),
    }


def parse_inputs(data):
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    raw = data.get("date")
    if not raw:
        raise ValueError("missing date (YYYY-MM-DD)")
    try:
        day = date.fromisoformat(str(raw))
    except ValueError:
        raise ValueError("bad date, use YYYY-MM-DD: %r" % (raw,))
    if "latitude" not in data:
        raise ValueError("missing latitude")
    latitude = float(data["latitude"])
    if not -90.0 <= latitude <= 90.0:
        raise ValueError("latitude out of range -90..90")
    illumination = data.get("moon_illumination", 0.0)
    illumination = 0.0 if illumination is None else float(illumination)
    if not 0.0 <= illumination <= 1.0:
        raise ValueError("moon_illumination out of range 0..1")
    return day, latitude, illumination


def plan(data):
    day, latitude, illumination = parse_inputs(data)
    rows = [evaluate(s, day, latitude, illumination) for s in SHOWERS]
    ranked = sorted(rows, key=lambda r: (-r["estimated_visible_per_hour"],
                                         r["days_to_peak"]))
    upcoming = min(rows, key=lambda r: r["days_to_peak"])
    best = ranked[0]
    advice = ["dark_site", "recline", "look_away", "adapt_eyes"]
    if illumination >= 0.6:
        advice.append("shield_moon")
    if best["estimated_visible_per_hour"] == 0:
        advice.append("wait_for_peak")
    return {
        "agent": "ara1402", "date": day.isoformat(), "latitude": latitude,
        "moon_illumination": illumination,
        "catalog_size": len(rows),
        "active_count": sum(1 for r in rows if r["active_today"]),
        "best_tonight": best, "next_peak": upcoming,
        "showers": ranked,
        "advice": advice,
    }


def demo_data():
    return {"date": "2026-12-13", "latitude": -23.5, "moon_illumination": 0.2}


def demo_plan():
    return plan(demo_data())


def chart_svg():
    """Annual ZHR timeline: one amber bar per shower at its peak day."""
    width, height = 880, 460
    x0, x1, y_base, y_top = 60, 840, 390, 90
    max_zhr = max(s["zhr"] for s in SHOWERS)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" '
           'role="img" aria-label="Meteor shower ZHR by peak date">',
           '<rect width="880" height="460" fill="#0b0a14"/>',
           '<text x="40" y="46" font-family="monospace" font-size="24" '
           'font-weight="700" fill="#fff7e0">ARA 1402 — ZHR by peak date</text>']
    for month in range(1, 13):
        doy = date(2025, month, 1).timetuple().tm_yday
        x = x0 + (doy - 1) / 364 * (x1 - x0)
        out.append(f'<line x1="{x:.1f}" y1="{y_top}" x2="{x:.1f}" y2="{y_base}" '
                   f'stroke="#ffffff" stroke-opacity="0.12"/>')
        out.append(f'<text x="{x - 8:.1f}" y="{y_base + 24}" font-family="monospace" '
                   f'font-size="12" fill="#d6c9a8">{"JFMAMJJASOND"[month - 1]}</text>')
    for s in SHOWERS:
        doy = _md(2025, s["peak"]).timetuple().tm_yday
        x = x0 + (doy - 1) / 364 * (x1 - x0)
        h = s["zhr"] / max_zhr * (y_base - y_top)
        out.append(f'<rect x="{x - 9:.1f}" y="{y_base - h:.1f}" width="18" '
                   f'height="{h:.1f}" rx="6" fill="#fbbf24"/>')
        out.append(f'<text x="{x - 9:.1f}" y="{y_base - h - 26:.1f}" '
                   f'font-family="monospace" font-size="13" font-weight="700" '
                   f'fill="#fde68a">{s["zhr"]}</text>')
        out.append(f'<text x="{x - 9:.1f}" y="{y_base - h - 8:.1f}" '
                   f'font-family="monospace" font-size="12" '
                   f'fill="#fff7e0">{s["name"]["en"]}</text>')
    out.append(f'<line x1="{x0}" y1="{y_base}" x2="{x1}" y2="{y_base}" '
               f'stroke="#fbbf24" stroke-opacity="0.6"/>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
