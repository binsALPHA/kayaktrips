# === Stage 19: Просмотр истории ===
# Project: KayakTrips
def format_trip_route(trip):
    name = trip.get("name")
    river = trip.get("river")
    length = trip.get("length")
    difficulty = trip.get("difficulty")

    if name is None:
        return "Неизвестный маршрут"

    header = f"Маршрут: {name}"

    if river is not None:
        header += f" — {river}"

    if length is not None:
        length_str = str(length)
        if "." in length_str:
            header += f", {length_str} км"
        else:
            header += f", {int(length)} км"

    if difficulty is not None:
        header += f", сложность: {difficulty}"

    return header


def format_trip_route_compact(trip):
    name = trip.get("name")
    river = trip.get("river")
    length = trip.get("length")

    if name is None:
        return "Неизвестный маршрут"

    parts = [name]

    if river is not None:
        parts.append(river)

    if length is not None:
        parts.append(str(length))

    return " / ".join(parts)
