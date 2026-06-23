from sqlalchemy.orm import Session
from app.models.TiposUsuarios import TiposUsuarios
from app.schemas.TiposUsuarios import TiposUsuariosCreate

def get_tipos_usuarios(db: Session):
    """Obtener todos los tipos de usuarios"""
    return db.query(TiposUsuarios).all()

def get_tipo_usuario(db: Session, id_tipo_usuario: int):
    """Obtener un tipo de usuario"""
    return db.query(TiposUsuarios).filter(TiposUsuarios.id == id_tipo_usuario).first()

def create_tipo_usuario(db: Session, tipo_usuario: TiposUsuariosCreate):
    nuevo_tipo_usuario = TiposUsuarios(nombre=tipo_usuario.nombre)
    db.add(nuevo_tipo_usuario)
    db.commit()
    db.refresh(nuevo_tipo_usuario)

    return nuevo_tipo_usuario