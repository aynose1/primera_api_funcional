from fastapi import Depends, APIRouter, Request
from sqlalchemy.orm import Session
from app.schemas.Salas import SalasResponse, SalasCreate
from app.database import get_db
from app.crud.salas import create_sala, get_salas
from app.config.security import validar_api_key
from app.crud.auth import obtener_usuario_actual
from app.crud.auth import requiere_rol
from app.models.Salas import Salas
from app.config.security import limiter

router = APIRouter(
    prefix='/salas',
    tags=['Salas']
)

@router.get('/', response_model=list[SalasResponse])
@limiter.limit('30/minute')
def obtener_salas(request: Request, db: Session=Depends(get_db), api_key_valida: bool = Depends(validar_api_key), usuario_actual=Depends(obtener_usuario_actual), rol: Salas=Depends(requiere_rol(1, 2))):
    return get_salas(db)

@router.post('/', response_model=SalasResponse)
@limiter.limit('30/minute')
def crear_sala(request: Request, sala: SalasCreate, db: Session=Depends(get_db), api_key_valida: bool = Depends(validar_api_key), usuario_actual=Depends(obtener_usuario_actual), rol: Salas=Depends(requiere_rol(2))):
    return create_sala(db, sala)