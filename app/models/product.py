from xml.dom.minidom import Text

from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy import ForeignKey

from ..database import Base

class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        nullable=False,
        index=True
        )

    description: Mapped[str] = mapped_column(
        Text
    )

    price: Mapped[float] = mapped_column(
        nullable=False,
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id")
    )

    image: Mapped[str] = mapped_column(
        nullable=False,
    )
