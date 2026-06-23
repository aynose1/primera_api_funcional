from sqlalchemy import Column, String, Integer, Date, Time, func, ForeignKey
from sqlalchemy.orm import relationship
from ..database import Base

class Reservas(Base):
    __tablename__ = 'reservas'

    id = Column(Integer, primary_key=True, index=True)
    fecha = Column(Date, nullable=False, default=func.current_date())
    hora = Column(Time, nullable=False, default=func.current_time())
    id_usuario = Column(Integer, ForeignKey('usuarios.id'))
    id_sala = Column(Integer, ForeignKey('salas.id'))

    usuario = relationship('Usuarios', back_populates='reserva')
    sala = relationship('Salas', back_populates='reserva')