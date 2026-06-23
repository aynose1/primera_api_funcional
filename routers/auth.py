from fastapi import APIRouter, Depends, HTTPException, Request
from app.schemas.auth import LoginRequest
from app.config.security import validar_api_key
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.Usuarios import Usuarios
from app.crud.auth import verificar_password, crear_token
from app.config.security import limiter

router = APIRouter(
    prefix='/login',
    tags=['Login']
)

@router.post('/')
@limiter.limit('5/minute')
def login(request: Request, datos: LoginRequest, api_key_valida: bool=Depends(validar_api_key), db: Session=Depends(get_db)):
    usuario = (db.query(Usuarios).filter(Usuarios.clave == datos.clave).first())
    
    if not usuario:
        raise HTTPException(
            status_code=401,
            detail={
                'error': 'Credenciales inválidas'
            }
        )
    if not verificar_password(datos.contrasena, usuario.contrasena):
        raise HTTPException(
            status_code=401,
            detail={
                'error': 'Credenciales Inválidas'
            }
        )
    token = crear_token(usuario)

    return {
        'mensaje': 'Login exitoso',
        'access_token': token,
        'token_type': 'bearer'
    }
