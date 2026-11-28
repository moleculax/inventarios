from sqlalchemy import Float, Identity, Integer, String
from sqlalchemy.orm import Mapped, mapped_column
from connect.conexion import Base


class Product(Base):
    __tablename__ = "product"

    id_product: Mapped[int] = mapped_column(
        Integer,
        Identity(always=True),
        primary_key=True
    )
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str] = mapped_column(String, nullable=False)
    price: Mapped[float] = mapped_column(Float(53), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
