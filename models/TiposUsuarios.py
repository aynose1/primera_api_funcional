from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from ..database import Base

class TiposUsuarios(Base):
    __tablename__ = 'tipos_usuarios'

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(40), nullable=False)

    usuario = relationship('Usuarios', back_populates="tipo_usuario")

