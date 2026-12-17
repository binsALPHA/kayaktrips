# === Stage 15: Слияние записей ===
# Project: KayakTrips
def select_route(route_a, route_b, field):
    """Сравнивает два маршрута по полю и возвращает победителя.

    Победителем считается маршрут, у которого значение поля лучше.
    Для числовых полей (длина) лучше — меньше. Для строковых полей
    (название, сложность) лучше — по заданному правилу сравнения.
    """
    value_a = getattr(route_a, field)
    value_b = getattr(route_b, field)

    is_shorter_better = field == "length"

    if is_shorter_better:
        winner = route_a if value_a <= value_b else route_b
    else:
        if field == "difficulty":
            order = {"easy": 1, "moderate": 2, "hard": 3, "extreme": 4}
            winner = route_a if order.get(value_a, 0) <= order.get(value_b, 0) else route_b
        else:
            winner = route_a if value_a <= value_b else route_b

    return winner


def merge_routes(route_a, route_b, field):
    """Объединяет две записи маршрута, выбирая победителя для каждого поля.

    Для каждого поля из route_a и route_b выбирается лучший вариант.
    Результат возвращается как новый маршрут с выбранными полями.
    """
    merged = route_b
    for field_name in ("name", "river", "length", "difficulty"):
        winner = select_route(route_a, route_b, field_name)
        setattr(merged, field_name, getattr(winner, field_name))
    return merged


if __name__ == "__main__":
    route_1 = type("Route", (), {"name": "Северный", "river": "Мста", "length": 120, "difficulty": "moderate"})()
    route_2 = type("Route", (), {"name": "Западный", "river": "Волга", "length": 90, "difficulty": "hard"})()

    best = merge_routes(route_1, route_2, "name")
    print("Лучший маршрут:", best.name)
    print("Река:", best.river)
    print("Длина:", best.length)
    print("Сложность:", best.difficulty)
