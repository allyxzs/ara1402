import argparse
import json
import sys
from .core import chart_svg, demo_plan, plan
from .server import serve

TEXT = {
    "en": {"title": "ARA 1402 — Meteor Shower Watch (demo, 2026-12-13)",
           "plan": "ARA 1402 — Meteor Shower Watch plan",
           "best": "best tonight", "next": "next peak", "in": "in", "days": "days",
           "visible": "est. visible/h", "active": "active"},
    "pt": {"title": "ARA 1402 — Observatório de Chuvas de Meteoros (demo, 2026-12-13)",
           "plan": "ARA 1402 — Plano de chuvas de meteoros",
           "best": "melhor hoje", "next": "próximo pico", "in": "em", "days": "dias",
           "visible": "visíveis est./h", "active": "ativas"},
    "es": {"title": "ARA 1402 — Observatorio de Lluvias de Meteoros (demo, 2026-12-13)",
           "plan": "ARA 1402 — Plan de lluvias de meteoros",
           "best": "mejor hoy", "next": "próximo pico", "in": "en", "days": "días",
           "visible": "visibles est./h", "active": "activas"},
}


def show(result, lang="en", demo=True):
    t = TEXT.get(lang, TEXT["en"])
    print(t["title"] if demo else t["plan"])
    print(f"date {result['date']} · latitude {result['latitude']} · "
          f"Moon {result['moon_illumination']} · {t['active']} "
          f"{result['active_count']}/{result['catalog_size']}")
    for r in result["showers"]:
        print(f"- {r['name'][lang]:<16} peak {r['peak']}  ZHR {r['zhr']:>3}  "
              f"{t['visible']} {r['estimated_visible_per_hour']:>5}  "
              f"({r['rating']}, radiant {r['radiant'][lang]})")
    b, n = result["best_tonight"], result["next_peak"]
    print(f"{t['best']}: {b['name'][lang]} {b['estimated_visible_per_hour']}/h · "
          f"{t['next']}: {n['name'][lang]} {t['in']} {n['days_to_peak']} {t['days']} "
          f"({n['next_peak_date']})")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1402 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1402")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(demo_plan(), a.lang)
        return 0
    if a.cmd == "plan":
        if not a.arg:
            print("usage: ara1402 plan exemplo/observacao.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(plan(data), a.lang, demo=False)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg())
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
