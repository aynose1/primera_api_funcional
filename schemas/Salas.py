from pydantic import BaseModel

class SalasBase(BaseModel):
    nombre: str

class SalasCreate(SalasBase):
    pass

class SalasResponse(SalasBase):
    id: int
    nombre: str

    model_config = {
        'from_attributes': True
    }