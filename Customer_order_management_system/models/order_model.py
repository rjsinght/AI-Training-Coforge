from sqlalchemy import String, Integer, Numeric, Column, ForeignKey, CheckConstraint

from sqlalchemy.orm import relationship

from config.database import Base


#CREATE CLASS FOR STRUCTURE

class Order(Base):
    __tablename__= "order"

    order_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    order_reference = Column(
        String(150),
        nullable=False
    )

    order_amount = Column(
        Numeric(12, 2),
        nullable=False
    )

    payment_method = Column(
        String(100),
        nullable=False
    )

    customer_id = Column(
        Integer,
        ForeignKey("customers.customer_id"),
        nullable=False
    )

    status = Column(
        String(20),
        default="Active",
        nullable=False
    )

    customer = relationship(
        "Customer",
        back_populates="orders"
    )

    __table_args__ = (
        CheckConstraint(
            "order_amount > 0",
            name="check_order_amount_positive"
        ),
    )