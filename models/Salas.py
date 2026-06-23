from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class Salas(Base):
    __tablename__ = 'salas'

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), unique=True, nullable=True)

    reserva = relationship('Reservas', back_populates='sala')