from fastapi import APIRouter, Depends, Request
from app.config.security import validar_api_key
from app.models.Usuarios import Usuarios
from app.crud.auth import obtener_usuario_actual
from app.config.security import limiter

router = APIRouter(
    prefix='/perfil',
    tags=['Pefil']
)

@router.get('/')
@limiter.limit('30/minute')
def perfil(request: Request, api_key_valida: bool=Depends(validar_api_key), usuario_actual: Usuarios=Depends(obtener_usuario_actual)):
    return {
        'id': usuario_actual.id,
        'clave': usuario_actual.clave,
        'nombre': usuario_actual.nombre,
        'apellido_paterno': usuario_actual.apellido_paterno,
        'apellido_materno': usuario_actual.apellido_materno,
        'contrasena': usuario_actual.contrasena,
        'tipo_usuario': usuario_actual.id_tipo_usuario
    }