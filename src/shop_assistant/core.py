"""Core of ARA 1298 Small Shop Assistant.

Automates the repetitive chores of a small shop from a plain inventory
list: reorder suggestions, price-label queue, ABC curve, dead-stock and
overstock flags, and a prioritised task list for the day. Pure standard
library, deterministic, offline.
"""
import math
from collections import Counter

LEAD_DAYS = 5          # supplier lead time used for reorder quantities
COVER_TARGET_DAYS = 14  # days of cover a reorder should restore


def _num(item, field, default=0.0):
    try:
        return float(item.get(field, default))
    except (TypeError, ValueError):
        raise ValueError(f"bad number in {field}: {item.get('sku')}")


def validate(items):
    if not items:
        raise ValueError("no items")
    seen = set()
    for it in items:
        sku = str(it.get("sku", "")).strip()
        if not sku:
            raise ValueError("item without sku")
        if sku in seen:
            raise ValueError(f"duplicate sku: {sku}")
        seen.add(sku)
        if not str(it.get("name", "")).strip():
            raise ValueError(f"item without name: {sku}")
        for field in ("stock", "min_stock", "price", "cost", "sold_7d"):
            if _num(it, field) < 0:
                raise ValueError(f"negative {field}: {sku}")
        promo = _num(it, "promo_pct")
        if not 0 <= promo < 100:
            raise ValueError(f"promo_pct out of range: {sku}")


def label_code(sku):
    """Deterministic shelf-label code with a check digit (weighted sum)."""
    digits = "".join(str(ord(c) % 10) for c in str(sku).upper())
    body = (digits + "000000000000")[:12]
    check = sum(int(d) * (3 if i % 2 else 1) for i, d in enumerate(body)) % 10
    return body + str(check)


def enrich(item):
    stock = _num(item, "stock")
    minimum = _num(item, "min_stock")
    price = _num(item, "price")
    cost = _num(item, "cost")
    sold7 = _num(item, "sold_7d")
    promo = _num(item, "promo_pct")
    daily = sold7 / 7.0
    cover = round(stock / daily, 1) if daily > 0 else None
    final_price = round(price * (1 - promo / 100.0), 2)
    if stock == 0:
        status = "out"
    elif stock <= minimum or (cover is not None and cover < LEAD_DAYS):
        status = "low"
    elif sold7 == 0 and stock > minimum:
        status = "dead"
    elif cover is not None and cover > 90:
        status = "overstock"
    else:
        status = "ok"
    needs_order = status in ("out", "low")
    target = max(minimum, daily * COVER_TARGET_DAYS)
    order_qty = int(math.ceil(target - stock)) if needs_order else 0
    order_qty = max(order_qty, 1) if needs_order else 0
    needs_label = bool(item.get("price_changed")) or promo > 0 or status == "out"
    return {
        "sku": str(item["sku"]), "name": str(item["name"]),
        "category": str(item.get("category", "general")),
        "stock": int(stock), "min_stock": int(minimum),
        "price": round(price, 2), "cost": round(cost, 2),
        "promo_pct": promo, "final_price": final_price,
        "sold_7d": int(sold7), "daily_sales": round(daily, 2),
        "cover_days": cover, "status": status,
        "margin_pct": round((final_price - cost) / final_price * 100, 1) if final_price else 0.0,
        "stock_value": round(stock * cost, 2),
        "retail_value": round(stock * final_price, 2),
        "weekly_revenue": round(sold7 * final_price, 2),
        "order_qty": order_qty,
        "order_cost": round(order_qty * cost, 2),
        "needs_label": needs_label,
        "label_code": label_code(item["sku"]),
    }


def abc_classes(enriched):
    """ABC curve by weekly revenue: A up to 70%, B up to 90%, else C."""
    total = sum(e["weekly_revenue"] for e in enriched)
    classes, cumulative = {}, 0.0
    for e in sorted(enriched, key=lambda x: -x["weekly_revenue"]):
        cumulative += e["weekly_revenue"]
        share = cumulative / total if total else 1.0
        classes[e["sku"]] = "A" if share <= 0.70 else ("B" if share <= 0.90 else "C")
    return classes


def build_tasks(enriched):
    """Prioritised chore list: restock first, then labels, then markdowns."""
    tasks = []
    for e in enriched:
        if e["status"] == "out":
            tasks.append({"priority": 1, "kind": "restock", "sku": e["sku"],
                          "detail": f"order {e['order_qty']} units (out of stock)"})
        elif e["status"] == "low":
            tasks.append({"priority": 2, "kind": "restock", "sku": e["sku"],
                          "detail": f"order {e['order_qty']} units (cover {e['cover_days']} d)"})
        if e["needs_label"]:
            tasks.append({"priority": 3, "kind": "label", "sku": e["sku"],
                          "detail": f"print shelf label {e['label_code']} at {e['final_price']:.2f}"})
        if e["status"] == "dead":
            tasks.append({"priority": 4, "kind": "markdown", "sku": e["sku"],
                          "detail": "no sales in 7 days: markdown or move to front shelf"})
        elif e["status"] == "overstock":
            tasks.append({"priority": 5, "kind": "count", "sku": e["sku"],
                          "detail": f"overstock ({e['cover_days']} d cover): pause reordering"})
    return sorted(tasks, key=lambda t: (t["priority"], t["sku"]))


def analyze(items):
    validate(items)
    enriched = [enrich(it) for it in items]
    classes = abc_classes(enriched)
    for e in enriched:
        e["abc"] = classes[e["sku"]]
    enriched.sort(key=lambda e: ({"out": 0, "low": 1, "dead": 2, "overstock": 3, "ok": 4}[e["status"]], e["sku"]))
    labels = [e for e in enriched if e["needs_label"]]
    orders = [e for e in enriched if e["order_qty"] > 0]
    by_status = dict(sorted(Counter(e["status"] for e in enriched).items()))
    by_category = dict(sorted(Counter(e["category"] for e in enriched).items()))
    return {
        "agent": "ara1298", "date": "2026-12-17",
        "skus": len(enriched),
        "units": sum(e["stock"] for e in enriched),
        "stock_value": round(sum(e["stock_value"] for e in enriched), 2),
        "retail_value": round(sum(e["retail_value"] for e in enriched), 2),
        "weekly_revenue": round(sum(e["weekly_revenue"] for e in enriched), 2),
        "by_status": by_status, "by_category": by_category,
        "labels_to_print": len(labels),
        "order_lines": len(orders),
        "order_units": sum(e["order_qty"] for e in orders),
        "order_cost": round(sum(e["order_cost"] for e in orders), 2),
        "items": enriched,
        "labels": labels,
        "tasks": build_tasks(enriched),
    }


def demo_items():
    return [
        {"sku": "CAF-250", "name": "Ground coffee 250 g", "category": "grocery",
         "stock": 4, "min_stock": 12, "price": 18.90, "cost": 11.20, "sold_7d": 35},
        {"sku": "ARR-5K", "name": "Rice 5 kg", "category": "grocery",
         "stock": 26, "min_stock": 10, "price": 27.50, "cost": 19.80, "sold_7d": 21},
        {"sku": "DET-1L", "name": "Laundry detergent 1 L", "category": "cleaning",
         "stock": 0, "min_stock": 8, "price": 14.90, "cost": 8.60, "sold_7d": 14},
        {"sku": "SAB-90", "name": "Bar soap 90 g", "category": "hygiene",
         "stock": 140, "min_stock": 30, "price": 3.50, "cost": 1.70, "sold_7d": 70,
         "price_changed": True},
        {"sku": "VEL-12", "name": "Candle pack x12", "category": "home",
         "stock": 48, "min_stock": 6, "price": 22.00, "cost": 12.00, "sold_7d": 0},
        {"sku": "CHO-100", "name": "Chocolate bar 100 g", "category": "grocery",
         "stock": 60, "min_stock": 20, "price": 8.90, "cost": 4.90, "sold_7d": 49,
         "promo_pct": 20},
        {"sku": "PIL-AA4", "name": "AA batteries x4", "category": "home",
         "stock": 9, "min_stock": 6, "price": 19.90, "cost": 10.50, "sold_7d": 7},
        {"sku": "CHA-50", "name": "Herbal tea 50 g", "category": "grocery",
         "stock": 200, "min_stock": 15, "price": 9.90, "cost": 5.10, "sold_7d": 7},
    ]


def _esc(text):
    return str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def chart_svg(items):
    """Stock vs minimum per SKU (light indigo, deterministic byte-for-byte)."""
    s = analyze(items)
    rows = sorted(s["items"], key=lambda e: e["sku"])
    max_v = max(max(e["stock"], e["min_stock"]) for e in rows) or 1
    height = 120 + len(rows) * 44
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {height}" role="img" aria-label="Stock versus minimum by SKU">',
           f'<rect width="880" height="{height}" fill="#eef2ff"/>',
           '<text x="40" y="48" font-family="monospace" font-size="24" font-weight="700" fill="#312e81">ARA 1298 — Stock vs minimum (units)</text>',
           '<text x="40" y="76" font-family="monospace" font-size="14" fill="#6366f1">bar = stock · tick = minimum · red = out/low</text>']
    colors = {"out": "#e11d48", "low": "#f59e0b", "dead": "#94a3b8", "overstock": "#38bdf8", "ok": "#6366f1"}
    for i, e in enumerate(rows):
        y = 104 + i * 44
        w = e["stock"] / max_v * 520
        tick = 230 + e["min_stock"] / max_v * 520
        out.append(f'<text x="40" y="{y + 20}" font-family="monospace" font-size="14" fill="#3730a3">{_esc(e["sku"])}</text>')
        out.append(f'<rect x="230" y="{y}" width="520" height="26" rx="13" fill="#e0e7ff"/>')
        out.append(f'<rect x="230" y="{y}" width="{w:.1f}" height="26" rx="13" fill="{colors[e["status"]]}"/>')
        out.append(f'<rect x="{tick:.1f}" y="{y - 4}" width="4" height="34" fill="#312e81"/>')
        out.append(f'<text x="764" y="{y + 20}" font-family="monospace" font-size="14" fill="#312e81">{e["stock"]}/{e["min_stock"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
