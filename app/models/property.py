from pydantic import BaseModel


class Property(BaseModel):
    id: int
    city: str
    neighborhood: str
    bedrooms: int
    bathrooms: int
    price: int
    description: str