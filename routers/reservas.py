from fastapi import APIRouter, Depends, Request
from app.schemas.Reservas import ReservasResponse, ReservasCreate
from sqlalchemy.orm import Session
from app.database import get_db
from app.crud.reservas import get_reservas, create_reserva
from app.config.security import validar_api_key
from app.crud.auth import obtener_usuario_actual
from app.models.Usuarios import Usuarios
from app.crud.auth import requiere_rol
from app.config.security import limiter

router = APIRouter(
    prefix='/reservas',
    tags=['Reservas']
)

@router.get('/', response_model=list[ReservasResponse])
@limiter.limit('30/minute')
def obtener_reservas(request: Request, api_key_valida: bool = Depends(validar_api_key), db: Session=Depends(get_db), usuario_actual=Depends(obtener_usuario_actual), rol: Usuarios=Depends(requiere_rol(2))):
    return get_reservas(db)

@router.post('/', response_model=ReservasResponse)
@limiter.limit('30/minute')
def crear_reserva(request: Request, reserva: ReservasCreate, api_key_valida: bool = Depends(validar_api_key), db: Session=Depends(get_db), usuario_actual=Depends(obtener_usuario_actual), rol: Usuarios=Depends(requiere_rol(2))):
    return create_reserva(db, reserva)