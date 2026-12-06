# === Stage 11: Теги ===
# Project: KayakTrips
from collections import defaultdict


class RouteTags:
    def __init__(self, tags=None):
        self._tags = set(tags or [])

    def add(self, tag):
        if tag:
            self._tags.add(tag)

    def remove(self, tag):
        return self._tags.discard(tag)

    def search(self, tag):
        return tag in self._tags


class Route:
    def __init__(self, name, river, length, difficulty, tags=None):
        self.name = name
        self.river = river
        self.length = length
        self.difficulty = difficulty
        self.tags = RouteTags(tags)

    def add_tag(self, tag):
        self.tags.add(tag)

    def remove_tag(self, tag):
        return self.tags.remove(tag)

    def search_tag(self, tag):
        return self.tags.search(tag)


class TagIndex:
    def __init__(self):
        self._by_tag = defaultdict(list)

    def add_route(self, route):
        for tag in route.tags._tags:
            self._by_tag[tag].append(route)

    def remove_route(self, route):
        for tag in route.tags._tags:
            self._by_tag[tag].discard(route)

    def search(self, tag):
        return list(self._by_tag.get(tag, []))


def build_index(routes):
    index = TagIndex()
    for route in routes:
        index.add_route(route)
    return index


def get_routes_by_tag(index, tag):
    return index.search(tag)


if __name__ == "__main__":
    routes = [
        Route("Канада-1", "Иртыш", 120, "легкий", ["река", "привод"]),
        Route("Волжский спуск", "Волга", 200, "средний", ["река", "длина"]),
        Route("Зубр", "Ветлуга", 90, "сложный", ["порог", "сложный"]),
    ]

    index = build_index(routes)

    print("Маршруты с тегом 'река':")
    for route in get_routes_by_tag(index, "река"):
        print(f"  - {route.name} ({route.river}, {route.length} км)")

    target = Route("Канада-1", "Иртыш", 120, "легкий")
    target.add_tag("привод")
    index.add_route(target)

    print("После добавления тега 'привод':")
    for route in get_routes_by_tag(index, "привод"):
        print(f"  - {route.name} ({route.river})")

    target.remove_tag("привод")
    index.remove_route(target)

    print("После удаления тега 'привод':")
    for route in get_routes_by_tag(index, "привод"):
        print(f"  - {route.name} ({route.river})")
