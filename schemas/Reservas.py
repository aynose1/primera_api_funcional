from pydantic import BaseModel
from datetime import date, time
from app.schemas.Usuarios import UsuariosResponse
from app.schemas.Salas import SalasResponse

class ReservasBase(BaseModel):
    fecha: date
    hora: time

class ReservasCreate(ReservasBase):
    id_usuario: int
    id_sala: int

class ReservasResponse(ReservasBase):
    id: int
    usuario: UsuariosResponse
    sala: SalasResponse

    model_config = {
        'from_attributes': True
    }