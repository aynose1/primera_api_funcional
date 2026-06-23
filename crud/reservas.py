from sqlalchemy.orm import Session

from app.models.Reservas import Reservas
from app.schemas.Reservas import ReservasCreate

def get_reservas(db: Session):
    return db.query(Reservas).all()

def get_reserva(db: Session, id: int):
    return db.query(Reservas).filter(Reservas.id == id).first()

def create_reserva(db: Session, reserva: ReservasCreate):
    nueva_reserva = Reservas(
        fecha=reserva.fecha,
        hora=reserva.hora,
        id_usuario=reserva.id_usuario,
        id_sala=reserva.id_sala
    )

    db.add(nueva_reserva)
    db.commit()
    db.refresh(nueva_reserva)
    return nueva_reserva