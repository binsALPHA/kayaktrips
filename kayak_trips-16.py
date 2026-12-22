# === Stage 16: Избранное ===
# Project: KayakTrips
import copy


class Route:
    def __init__(self, name, river, length, difficulty):
        self.name = name
        self.river = river
        self.length = length
        self.difficulty = difficulty
        self.is_favorite = False

    def toggle_favorite(self):
        self.is_favorite = not self.is_favorite

    def mark_favorite(self):
        self.is_favorite = True

    def unmark_favorite(self):
        self.is_favorite = False

    def is_favorite(self):
        return self._is_favorite

    @is_favorite.setter
    def is_favorite(self, value):
        self._is_favorite = bool(value)


def is_route_favorite(route):
    return route.is_favorite


def toggle_route_favorite(route):
    route.toggle_favorite()
    return route.is_favorite


def add_to_favorites(routes, route):
    if route not in routes:
        raise ValueError("Маршрут не найден в списке")
    route.mark_favorite()
    return route


def remove_from_favorites(routes, route):
    if route not in routes:
        raise ValueError("Маршрут не найден в списке")
    route.unmark_favorite()
    return route


def get_favorite_routes(routes):
    return [route for route in routes if route.is_favorite]


def copy_route(route):
    return copy.copy(route)


if __name__ == "__main__":
    routes = [
        Route("Ленские воды", "Лена", 1200, "сложный"),
        Route("Удмуртские пороги", "Вятка", 200, "средний"),
    ]
    add_to_favorites(routes, routes[0])
    print(get_favorite_routes(routes))
    toggle_route_favorite(routes[1])
    print(get_favorite_routes(routes))
