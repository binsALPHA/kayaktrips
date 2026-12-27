# === Stage 18: История изменений ===
# Project: KayakTrips
class RouteHistory:
    def __init__(self, route_name):
        self.route_name = route_name
        self.changes = []

    def add_change(self, field, old_value, new_value, date):
        self.changes.append(
            {
                "route": self.route_name,
                "field": field,
                "old_value": old_value,
                "new_value": new_value,
                "date": date,
            }
        )

    def get_changes(self, field=None, since=None):
        result = self.changes
        if field is not None:
            result = [c for c in result if c["field"] == field]
        if since is not None:
            result = [c for c in result if c["date"] >= since]
        return result

    def __len__(self):
        return len(self.changes)

    def __str__(self):
        if not self.changes:
            return "История изменений пуста"
        lines = []
        for c in self.changes:
            lines.append(
                f'{c["date"]}: {c["field"]} {c["old_value"]} -> {c["new_value"]}'
            )
        return "\n".join(lines)


def create_route_history(route):
    return RouteHistory(route.get("name", "Безымянный маршрут"))


def log_route_change(route_history, field, new_value, date=None):
    old_value = _get_field_value(route, field)
    if old_value == new_value:
        return
    route[field] = new_value
    route_history.add_change(
        field, old_value, new_value, date or _today()
    )


def _get_field_value(route, field):
    return getattr(route, field, None)


def _today():
    from datetime import date as _date

    return _date.today().isoformat()
