from pydantic import BaseModel

class TiposUsuariosBase(BaseModel):
    nombre: str

class TiposUsuariosCreate(TiposUsuariosBase):
    pass

class TiposUsuariosResponse(TiposUsuariosBase):
    id: int
    nombre: str

    model_config = {
        'from_attributes': True
    }