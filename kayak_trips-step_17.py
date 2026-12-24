# === Stage 17: Статусы записей ===
# Project: KayakTrips
import enum


class RouteStatus(enum.Enum):
    DRAFT = "draft"
    APPROVED = "approved"
    ACTIVE = "active"
    ARCHIVED = "archived"
    DISCARDED = "discarded"

    def __str__(self):
        return self.value


# Статусы, в которых маршрут может находиться
VALID_STATUSES = list(RouteStatus)

# Таблица допустимых переходов между статусами
TRANSITIONS = {
    RouteStatus.DRAFT: [RouteStatus.APPROVED, RouteStatus.DISCARDED],
    RouteStatus.APPROVED: [RouteStatus.ACTIVE, RouteStatus.DRAFT, RouteStatus.DISCARDED],
    RouteStatus.ACTIVE: [RouteStatus.ARCHIVED, RouteStatus.DRAFT],
    RouteStatus.ARCHIVED: [RouteStatus.DRAFT],
    RouteStatus.DISCARDED: [],
}


def is_valid_transition(from_status, to_status):
    return to_status in TRANSITIONS.get(from_status, [])


def next_statuses(status):
    return TRANSITIONS.get(status, [])


def set_status(status, new_status):
    if is_valid_transition(status, new_status):
        return new_status
    return status


def can_be_finalized(status):
    return RouteStatus.DISCARDED in TRANSITIONS.get(status, [])
