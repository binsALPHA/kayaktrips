# === Stage 9: Сортировка записей ===
# Project: KayakTrips
def sort_routes_by_name(routes, reverse=False):
    """Сортирует маршруты по названию (возрастание/убывание)."""
    return sorted(routes, key=lambda r: r["название"], reverse=reverse)


def sort_routes_by_created(routes, reverse=False):
    """Сортирует маршруты по дате создания (возрастание/убывание)."""
    return sorted(routes, key=lambda r: r["created"], reverse=reverse)


def sort_routes(routes, field="название", reverse=False):
    """Универсальная сортировка маршрутов по заданному полю."""
    return sorted(routes, key=lambda r: r.get(field), reverse=reverse)


def sort_routes_multiple(routes, fields=("название", "created"), reverse=False):
    """Сортировка по нескольким полям (по возрастанию/убыванию)."""
    return sorted(
        routes,
        key=lambda r: tuple(r.get(field) for field in fields),
        reverse=reverse,
    )


def sort_routes_by_name_and_created(routes, reverse=False):
    """Сортировка по названию и дате создания."""
    return sort_routes_multiple(
        routes,
        fields=("название", "created"),
        reverse=reverse,
    )


def sort_routes_by_created_and_name(routes, reverse=False):
    """Сортировка по дате создания и названию."""
    return sort_routes_multiple(
        routes,
        fields=("created", "название"),
        reverse=reverse,
    )


def sort_routes_by_name_then_created_then_difficulty(routes, reverse=False):
    """Сортировка по названию, дате создания и сложности."""
    return sort_routes_multiple(
        routes,
        fields=("название", "created", "сложность"),
        reverse=reverse,
    )


def sort_routes_by_name_then_difficulty_then_created(routes, reverse=False):
    """Сортировка по названию, сложности и дате создания."""
    return sort_routes_multiple(
        routes,
        fields=("название", "сложность", "created"),
        reverse=reverse,
    )


def sort_routes_by_name_then_created_then_length(routes, reverse=False):
    """Сортировка по названию, дате создания и длине."""
    return sort_routes_multiple(
        routes,
        fields=("название", "created", "длина"),
        reverse=reverse,
    )


def sort_routes_by_name_then_length_then_created(routes, reverse=False):
    """Сортировка по названию, длине и дате создания."""
    return sort_routes_multiple(
        routes,
        fields=("название", "длина", "created"),
        reverse=reverse,
    )


def sort_routes_by_name_then_created_then_difficulty_then_length(routes, reverse=False):
    """Сортировка по названию, дате создания, сложности и длине."""
    return sort_routes_multiple(
        routes,
        fields=("название", "created", "сложность", "длина"),
        reverse=reverse,
    )
