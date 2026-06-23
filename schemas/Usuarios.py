from pydantic import BaseModel
from app.schemas.TiposUsuarios import TiposUsuariosResponse

class UsuariosBase(BaseModel):
    clave: int
    nombre: str
    apellido_paterno: str
    apellido_materno: str

class UsuariosCreate(UsuariosBase):
    contrasena: str
    id_tipo_usuario: int

class UsuariosResponse(UsuariosBase):
    id: int
    tipo_usuario: TiposUsuariosResponse

    model_config = {
        'from_attributes': True
    }