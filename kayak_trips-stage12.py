# === Stage 12: Группировка ===
# Project: KayakTrips
def group_by_river(trips):
    grouped = {}
    for trip in trips:
        river = trip["river"]
        grouped.setdefault(river, []).append(trip)
    return grouped


def count_by_river(trips):
    grouped = group_by_river(trips)
    return {river: len(trips_in_river) for river, trips_in_river in grouped.items()}


def group_and_count(trips):
    grouped = group_by_river(trips)
    counts = count_by_river(trips)
    return grouped, counts


class RiverTrip:
    def __init__(self, name, river, length, difficulty):
        self.name = name
        self.river = river
        self.length = length
        self.difficulty = difficulty


def demonstrate():
    example_trips = [
        RiverTrip("Ласточка", "Неман", 45, "easy"),
        RiverTrip("Зубр", "Висла", 60, "medium"),
        RiverTrip("Лен", "Неман", 25, "easy"),
        RiverTrip("Медвежья", "Висла", 80, "hard"),
    ]
    grouped, counts = group_and_count(example_trips)
    print("Группировка по рекам:")
    for river in sorted(grouped):
        print(f"  {river}: {len(grouped[river])} маршрутов")
    return grouped, counts


if __name__ == "__main__":
    demonstrate()
