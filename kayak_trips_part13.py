# === Stage 13: Постраничный вывод ===
# Project: KayakTrips
import math


def paginate_routes(routes, page_number, page_size):
    """Разбивает список маршрутов на страницы.

    Возвращает кортеж (маршруты_страницы, общее_число_страниц).
    Если номер страницы меньше 1, берётся первая страница.
    """
    if page_number < 1:
        page_number = 1

    if page_size < 1:
        page_size = 1

    total_pages = math.ceil(len(routes) / page_size)

    if page_number > total_pages:
        page_number = total_pages

    start_index = (page_number - 1) * page_size
    end_index = start_index + page_size
    page_routes = routes[start_index:end_index]

    return page_routes, total_pages


def is_last_page(page_number, total_pages):
    """Удобный хелпер: True, если текущая страница последняя."""
    return page_number >= total_pages
