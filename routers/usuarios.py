from app.schemas.Usuarios import UsuariosCreate, UsuariosResponse
from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from app.database import get_db
from app.crud.usuarios import get_usuarios, create_usuario
from app.config.security import validar_api_key
from app.crud.auth import obtener_usuario_actual
from app.models.Usuarios import Usuarios
from app.crud.auth import requiere_rol
from app.config.security import limiter

router = APIRouter(
    prefix='/usuarios',
    tags=['Usuarios']
)

@router.get('/', response_model=list[UsuariosResponse])
@limiter.limit('30/minute')
def obtener_usuarios(request: Request, api_key_valida: bool = Depends(validar_api_key), db: Session=Depends(get_db), usuario_actual=Depends(obtener_usuario_actual), rol: Usuarios=Depends(requiere_rol(2))):
    return get_usuarios(db)

@router.post('/', response_model=UsuariosResponse)
@limiter.limit('30/minute')
def crear_usuario(request: Request, usuario: UsuariosCreate,  api_key_valida: bool = Depends(validar_api_key), db: Session=Depends(get_db), usuario_actual=Depends(obtener_usuario_actual), rol: Usuarios=Depends(requiere_rol(1, 2))):
    return create_usuario(db, usuario)

