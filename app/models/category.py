from sqlalchemy.orm import relationship, Mapped, mapped_column
from ..database import Base


class Category(Base):
    __tablename__ = 'categories'

    id: Mapped[int] =  mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        nullable=False,
        unique=True,
        index=True
    )

    slug: Mapped[str] = mapped_column(
        nullable=False,
        index=True,
        unique=True
    )

    products = relationship(
        "Product",
        back_populates="category"
    )

    def __repr__(self):
        return f"<Category(id={self.id}, name='{self.name}')>"