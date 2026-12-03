# === Stage 10: Текстовый поиск ===
# Project: KayakTrips
import re


def highlight_matches(text, needle, case_insensitive=True):
    if not needle:
        return text
    pattern = re.escape(needle)
    if case_insensitive:
        pattern = "(?i)" + pattern
    marker = "\033[7m"
    reset = "\033[0m"
    return re.sub(
        pattern,
        marker + r"\1" + reset,
        text,
    )


def search_routes(routes, query):
    results = []
    for route in routes:
        haystack = " ".join(
            field
            for field in (
                getattr(route, "name", ""),
                getattr(route, "river", ""),
            )
            if field
        )
        if query.lower() in haystack.lower():
            results.append(
                highlight_matches(
                    "Маршрут: " + route.name,
                    query,
                )
            )
    return results


def format_search_result(text):
    return text


if __name__ == "__main__":
    sample_routes = [
        {"name": "Белая", "river": "река Белая"},
        {"name": "Вятка", "river": "река Вятка"},
        {"name": "Сылва", "river": "река Сылва"},
    ]
    for result in search_routes(sample_routes, "белая"):
        print(format_search_result(result))
