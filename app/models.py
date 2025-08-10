from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Engine(Base):
    __tablename__ = 'engines'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    description = Column(String)
    power_hp = Column(Integer)
    torque_kgfm = Column(Float)
    cylinders = Column(Integer)
    layout = Column(String)
    aspiration = Column(String)


class Transmission(Base):
    __tablename__ = 'transmissions'
    id = Column(Integer, primary_key=True)
    type = Column(String)
    gears = Column(Integer)
    drive_type = Column(String)


class CarBody(Base):
    __tablename__ = 'car_bodies'
    id = Column(Integer, primary_key=True)
    style = Column(String)
    doors = Column(Integer)
    length_mm = Column(Float)
    width_mm = Column(Float)
    height_mm = Column(Float)
    trunk_capacity_l = Column(Float)


class Car(Base):
    __tablename__ = 'cars'

    id = Column(Integer, primary_key=True)
    brand = Column(String)
    model = Column(String)
    year = Column(Integer)
    car_body_id = Column(Integer, ForeignKey('car_bodies.id'))
    engine_id = Column(Integer, ForeignKey('engines.id'))
    fuel_type = Column(String)
    color = Column(String)
    transmission_id = Column(Integer, ForeignKey('transmissions.id'))
    price = Column(Float)

    car_body = relationship("CarBody")
    engine = relationship("Engine")
    transmission = relationship("Transmission")
