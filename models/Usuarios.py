from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Usuarios(Base):
    __tablename__ = 'usuarios'

    id = Column(Integer, primary_key=True, index=True)
    clave = Column(Integer, unique=True, nullable=False)
    nombre = Column(String(50), nullable=False)
    apellido_paterno = Column(String(50), nullable=False)
    apellido_materno = Column(String(50), nullable=False)
    contrasena = Column(String(255), nullable=False)
    id_tipo_usuario = Column(Integer, ForeignKey('tipos_usuarios.id'))

    tipo_usuario = relationship('TiposUsuarios', back_populates='usuario')
    reserva = relationship('Reservas', back_populates='usuario')