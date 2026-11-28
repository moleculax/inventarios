from pydantic import BaseModel, ConfigDict


class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    quantity: int


class ProductResponse(ProductCreate):
    id_product: int

    model_config = ConfigDict(from_attributes=True)


class ProductRead(ProductResponse):
    pass


class ProductUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    price: float | None = None
    quantity: int | None = None

    model_config = ConfigDict(from_attributes=True)


class CheckStockResponse(BaseModel):
    id_product: int
    name: str
    in_stock: bool
    available_quantity: int

    model_config = ConfigDict(from_attributes=True)
