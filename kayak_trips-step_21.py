# === Stage 21: Недельный отчёт ===
# Project: KayakTrips
def build_weekly_report(route, campsite):
    """Собрать недельный отчёт по маршруту и стоянке в виде текстовой таблицы."""
    separator = "=" * 40
    line = "-" * 40

    rows = [
        [separator, separator],
        ["НЕДЕЛЬНЫЙ ОТЧЁТ ПО ПОХОДУ", "НЕДЕЛЬНЫЙ ОТЧЁТ ПО СТАЯНКЕ"],
        [line, line],
        ["Название маршрута:", route.get("название", "—")],
        ["Река:", route.get("река", "—")],
        ["Длина (км):", route.get("длина", "—")],
        ["Сложность:", route.get("сложность", "—")],
        [line, line],
        ["Название стоянки:", campsite.get("название", "—")],
        ["Река:", campsite.get("река", "—")],
        ["Берег:", campsite.get("берег", "—")],
        ["Территория:", campsite.get("территория", "—")],
        ["Возможности:", campsite.get("возможности", "—")],
        [line, line],
        ["Дни в походе:", route.get("дни", "—")],
        ["Суммарная дистанция:", route.get("длина", "—") + " км"],
        ["Оценка стоянки:", campsite.get("оценка", "—")],
        [separator, separator],
    ]

    width = 80
    lines_out = []
    for i in range(0, len(rows), 2):
        left = rows[i][0]
        right = rows[i][1] if i + 1 < len(rows) else ""
        left_cell = left.ljust(width // 2)
        right_cell = right.rjust(width // 2)
        lines_out.append(left_cell + "|" + right_cell)

    return "\n".join(lines_out)


def print_weekly_report(route, campsite):
    """Вывести собранный недельный отчёт на экран."""
    report = build_weekly_report(route, campsite)
    print(report)


if __name__ == "__main__":
    sample_route = {
        "название": "Байкало-Ленское",
        "река": "Лена",
        "длина": 1200,
        "сложность": "средняя",
        "дни": 21,
    }
    sample_campsite = {
        "название": "Остров Святого Носа",
        "река": "Лена",
        "берег": "правый",
        "территория": "остров",
        "возможности": "вода, дрова, рыба",
        "оценка": "отличная",
    }
    print_weekly_report(sample_route, sample_campsite)
