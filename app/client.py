from app.server import query_cars


def send_request(filters: dict):
    return query_cars(filters)
