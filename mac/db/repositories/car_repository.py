from sqlalchemy.orm import Session
from mac.db.models.car import Car
from mac.schemas.car_schema import CarCreate, CarUpdate


def create_car(db: Session, car: CarCreate):
    new_car = Car(**car.model_dump())
    db.add(new_car)
    db.commit()
    db.refresh(new_car)
    return new_car


def get_cars(db: Session):
    return db.query(Car).all()


def get_car_by_id(db: Session, car_id: int):
    return db.query(Car).filter(Car.id == car_id).first()


def update_car(db: Session, car_id: int, car_update: CarUpdate):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        return None

    for key, value in car_update.model_dump(exclude_unset=True).items():
        setattr(car, key, value)

    db.commit()
    db.refresh(car)
    return car


def delete_car(db: Session, car_id: int):
    car = db.query(Car).filter(Car.id == car_id).first()
    if not car:
        return None
    db.delete(car)
    db.commit()
    return car

