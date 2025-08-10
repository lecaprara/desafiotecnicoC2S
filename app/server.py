from app.database import SessionLocal
from app.models import Car, CarBody, Engine, Transmission
from sqlalchemy.orm import joinedload


def query_cars(filters: dict):
    session = SessionLocal()
    query = session.query(Car).join(CarBody).join(Engine).join(Transmission)

    if 'brand' in filters:
        query = query.filter(Car.brand.ilike(f"%{filters['brand']}%"))
    if 'year' in filters:
        query = query.filter(Car.year == filters['year'])
    if 'fuel_type' in filters:
        query = query.filter(Car.fuel_type.ilike(f"%{filters['fuel_type']}%"))
    if 'color' in filters:
        query = query.filter(Car.color.ilike(f"%{filters['color']}%"))

    results = query.options(
        joinedload(Car.car_body),
        joinedload(Car.engine),
        joinedload(Car.transmission)
    ).all()

    return results
