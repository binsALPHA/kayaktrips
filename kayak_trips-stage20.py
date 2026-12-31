# === Stage 20: Общая сводка ===
# Project: KayakTrips
def summarize_routes(routes):
    """Формирует сводку по всем маршрутам: общее количество,
    распределение по рекам и самые свежие записи (последние по
    дате создания/изменения)."""
    if not routes:
        return {
            "total": 0,
            "by_river": {},
            "latest": [],
        }

    total = len(routes)
    by_river = {}
    for route in routes:
        river = route.get("river")
        if river is None:
            river = "без_уточнения"
        by_river[river] = by_river.get(river, 0) + 1

    latest = sorted(
        routes,
        key=lambda r: r.get("created_at") or r.get("updated_at") or "",
        reverse=True,
    )[:5]

    return {
        "total": total,
        "by_river": by_river,
        "latest": latest,
    }


def format_route_summary(routes):
    """Возвращает читаемую текстовую сводку по маршрутам."""
    summary = summarize_routes(routes)
    lines = []
    lines.append("Сводка по маршрутам:")
    lines.append(f"Всего: {summary['total']}")
    lines.append("По рекам:")
    for river, count in sorted(
        summary["by_river"].items(), key=lambda kv: kv[1], reverse=True
    ):
        lines.append(f"  {river}: {count}")
    lines.append("Самые свежие:")
    for route in summary["latest"]:
        lines.append(f"  {route.get('title')!r} ({route.get('river')})")
    return "\n".join(lines)
