from sqlalchemy.orm import Session
from app.models.Salas import Salas
from app.schemas.Salas import SalasCreate

def get_salas(db: Session):
    return db.query(Salas).all()

def get_sala(db: Session, id: int):
    return db.query(Salas).filter(Salas.id == id).first()

def create_sala(db: Session, nombre: SalasCreate):
    nueva_sala = Salas(nombre=nombre.nombre)
    db.add(nueva_sala)
    db.commit()
    db.refresh(nueva_sala)
    return nueva_sala

