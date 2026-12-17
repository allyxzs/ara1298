import argparse, json, sys
from .core import analyze, chart_svg, demo_items
from .server import serve

TITLES = {"en": "ARA 1298 — Small Shop Assistant (demo, 2026-12-17)",
          "pt": "ARA 1298 — Assistente de Pequenas Lojas (demo, 2026-12-17)",
          "es": "ARA 1298 — Asistente de Pequeñas Tiendas (demo, 2026-12-17)"}
SUMMARY = {"en": "{skus} SKUs · {units} units · {labels} labels to print · reorder {lines} lines / {ounits} units / {cost:.2f}",
           "pt": "{skus} SKUs · {units} unidades · {labels} etiquetas a imprimir · reposição {lines} linhas / {ounits} unidades / {cost:.2f}",
           "es": "{skus} SKUs · {units} unidades · {labels} etiquetas por imprimir · reposición {lines} líneas / {ounits} unidades / {cost:.2f}"}


def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for e in summary["items"]:
        cover = "  inf" if e["cover_days"] is None else f"{e['cover_days']:>5.1f}"
        print(f"- {e['sku']:<8} {e['name']:<24} {e['status']:<9} stock {e['stock']:>4}/{e['min_stock']:<4} "
              f"cover {cover} d  price {e['final_price']:>7.2f}  ABC {e['abc']}  order {e['order_qty']}")
    print(SUMMARY.get(lang, SUMMARY["en"]).format(
        skus=summary["skus"], units=summary["units"], labels=summary["labels_to_print"],
        lines=summary["order_lines"], ounits=summary["order_units"], cost=summary["order_cost"]))
    for t in summary["tasks"][:5]:
        print(f"  task {t['priority']}. {t['kind']} {t['sku']} — {t['detail']}")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1298 1.0.0")
        return 0
    ap = argparse.ArgumentParser(prog="ara1298")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "automate", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        show(analyze(demo_items()), a.lang)
        return 0
    if a.cmd == "automate":
        if not a.arg:
            print("usage: ara1298 automate exemplo/loja.json", file=sys.stderr)
            return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["items"]), a.lang)
        return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_items()))
        print("wrote", out)
        return 0
    if a.cmd == "serve":
        serve()
        return 0
    return 2
