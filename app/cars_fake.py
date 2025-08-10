from app.models import Car, Engine, Transmission, CarBody
from app.database import SessionLocal, init_db
import random

init_db()
session = SessionLocal()

engines = [
    Engine(name="1.6L Turbo", description="Motor 1.6L turbo", power_hp=167,
           torque_kgfm=24.2, cylinders=4, layout="Inline", aspiration="Turbocharged"),
    Engine(name="2.0L", description="Motor 2.0L aspirado", power_hp=140,
           torque_kgfm=18.0, cylinders=4, layout="Inline", aspiration="Naturally Aspirated"),
    Engine(name="3.0L V6", description="Motor V6 3.0L turbo", power_hp=290,
           torque_kgfm=34.2, cylinders=6, layout="V", aspiration="Turbocharged"),
]
session.add_all(engines)

transmissions = [
    Transmission(type="Manual", gears=5, drive_type="Traseira"),
    Transmission(type="Automático", gears=6, drive_type="Dianteira"),
    Transmission(type="CVT", gears=0, drive_type="4x4"),
]
session.add_all(transmissions)

car_bodies = [
    CarBody(style="Sedan", doors=4, length_mm=4700,
            width_mm=1800, height_mm=1450, trunk_capacity_l=500),
    CarBody(style="Hatch", doors=4, length_mm=4200,
            width_mm=1750, height_mm=1450, trunk_capacity_l=350),
    CarBody(style="SUV", doors=5, length_mm=4800, width_mm=1900,
            height_mm=1700, trunk_capacity_l=650),
]
session.add_all(car_bodies)

session.commit()

brands = ['Toyota', 'Ford', 'Chevrolet', 'Honda', 'Volkswagen']
models = ['Corolla', 'Fiesta', 'Cruze', 'Civic', 'Golf']
fuel_types = ['Gasolina', 'Etanol', 'Diesel', 'Elétrico']
colors = ['Preto', 'Branco', 'Prata', 'Azul', 'Vermelho']

for _ in range(100):
    car = Car(
        brand=random.choice(brands),
        model=random.choice(models),
        year=random.randint(2000, 2023),
        car_body=random.choice(car_bodies),
        engine=random.choice(engines),
        fuel_type=random.choice(fuel_types),
        color=random.choice(colors),
        transmission=random.choice(transmissions),
        price=round(random.uniform(20000, 300000), 2)
    )
    session.add(car)

session.commit()
session.close()
