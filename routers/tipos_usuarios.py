from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.TiposUsuarios import TiposUsuariosCreate, TiposUsuariosResponse
from app.crud.tipos_usuarios import create_tipo_usuario, get_tipos_usuarios
from app.config.security import validar_api_key
from app.crud.auth import obtener_usuario_actual
from app.models.TiposUsuarios import TiposUsuarios
from app.crud.auth import requiere_rol
from app.config.security import limiter

router = APIRouter(
    prefix='/tipos-usuarios',
    tags=['Tipos Usuarios']
)

@router.get('/', response_model=list[TiposUsuariosResponse])
@limiter.limit('30/minute')
def obtener_tipos_usuarios(request: Request, api_key_valida: bool = Depends(validar_api_key), db: Session = Depends(get_db), usuario_actual=Depends(obtener_usuario_actual), rol: TiposUsuarios=Depends(requiere_rol(2))):
    return get_tipos_usuarios(db)

@router.post('/', response_model=TiposUsuariosResponse)
@limiter.limit('30/minute')
def crear_tipo_usuario(request: Request, tipo_usuario: TiposUsuariosCreate, api_key_valida: bool = Depends(validar_api_key), db: Session = Depends(get_db), usuario_actual=Depends(obtener_usuario_actual), rol: TiposUsuarios=Depends(requiere_rol(2))):
    return create_tipo_usuario(db, tipo_usuario)
