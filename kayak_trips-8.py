# === Stage 8: Фильтрация записей ===
# Project: KayakTrips
def filter_routes_by_river(routes, river):
    return [route for route in routes if route.get("river") == river]


def filter_routes_by_date_range(routes, start_date, end_date):
    start = start_date
    end = end_date
    filtered = []
    for route in routes:
        if "start_date" in route and "end_date" in route:
            if start <= route["start_date"] <= end:
                filtered.append(route)
        else:
            filtered.append(route)
    return filtered


def filter_routes(routes, river=None, start_date=None, end_date=None):
    result = routes
    if river is not None:
        result = filter_routes_by_river(result, river)
    if start_date is not None or end_date is not None:
        result = filter_routes_by_date_range(result, start_date, end_date)
    return result


def parse_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        return None


def find_route_by_id(routes, route_id):
    for route in routes:
        if route.get("id") == route_id:
            return route
    return None


def get_route_details(route):
    return {
        "id": route.get("id"),
        "name": route.get("name"),
        "river": route.get("river"),
        "length_km": route.get("length_km"),
        "difficulty": route.get("difficulty"),
        "start_date": route.get("start_date"),
        "end_date": route.get("end_date"),
        "campsites": route.get("campsites", []),
    }


def get_route_statistics(routes):
    total_routes = len(routes)
    total_length = sum(route.get("length_km", 0) for route in routes)
    rivers = set(route.get("river") for route in routes)
    return {
        "total_routes": total_routes,
        "total_length_km": total_length,
        "rivers": sorted(rivers),
        "average_length": total_length / total_routes if total_routes > 0 else 0,
    }
