# === Stage 14: Поиск дубликатов ===
# Project: KayakTrips
from collections import defaultdict


def normalize_route_name(name):
    return " ".join(name.strip().split()).lower()


def normalize_route_river(river):
    return " ".join(river.strip().split()).lower()


def normalize_route_length(length):
    return round(float(length))


def normalize_route_difficulty(difficulty):
    return str(difficulty).strip().lower()


def normalize_route(route):
    return (
        normalize_route_name(route.get("name")),
        normalize_route_river(route.get("river")),
        normalize_route_length(route.get("length")),
        normalize_route_difficulty(route.get("difficulty")),
    )


def find_duplicate_routes(routes):
    normalized_index = defaultdict(list)

    for route in routes:
        key = normalize_route(route)
        normalized_index[key].append(route)

    duplicates = {
        key: group
        for key, group in normalized_index.items()
        if len(group) > 1
    }

    duplicated_groups = [
        group
        for _, group in sorted(duplicates.items())
        if len(group) > 1
    ]

    return duplicated_groups


def find_duplicate_route_indices(routes):
    normalized_index = defaultdict(list)

    for index, route in enumerate(routes):
        key = normalize_route(route)
        normalized_index[key].append(index)

    duplicates = {
        key: indices
        for key, indices in normalized_index.items()
        if len(indices) > 1
    }

    return [
        indices
        for _, indices in sorted(duplicates.items())
        if len(indices) > 1
    ]
