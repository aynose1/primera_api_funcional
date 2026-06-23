from pydantic import BaseModel

class LoginRequest(BaseModel):
    clave: int
    contrasena: str

    