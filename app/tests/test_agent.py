from app.server import query_cars


def test_query_by_brand():
    filters = {"brand": "Toyota"}
    results = query_cars(filters)
    assert isinstance(results, list)
    assert all("Toyota" in car.brand for car in results)


def test_query_by_year():
    filters = {"year": 2020}
    results = query_cars(filters)
    assert all(car.year == 2020 for car in results)
