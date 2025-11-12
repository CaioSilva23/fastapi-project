from pydantic import BaseModel, ConfigDict


class CarBase(BaseModel):
    brand: str
    model: str
    year: int
    price: float


class CarCreate(CarBase):
    pass


class CarUpdate(BaseModel):
    brand: str | None = None
    model: str | None = None
    year: int | None = None
    price: float | None = None


class CarOut(CarBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

