import bcrypt
from sqlalchemy.orm import Session

from app.models.Usuarios import Usuarios
from app.schemas.Usuarios import UsuariosCreate
from app.crud.auth import hash_password


def get_usuarios(db: Session):
    return db.query(Usuarios).all()

def get_usuario(db: Session, id: int):
    return db.query(Usuarios).filter(Usuarios.id == id).first()

def get_usuario_por_clave(db: Session, clave: int):
    return db.query(Usuarios).filter(Usuarios.clave == clave).first()

def create_usuario(db: Session, usuario: UsuariosCreate):
    nuevo_usuario = Usuarios(
        clave=usuario.clave,
        nombre=usuario.nombre,
        apellido_paterno=usuario.apellido_paterno,
        apellido_materno=usuario.apellido_materno,
        contrasena=hash_password(usuario.contrasena),
        id_tipo_usuario=usuario.id_tipo_usuario
        )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

def get_usuario_por_clave(db: Session, clave: int):
    return db.query(Usuarios).filter(Usuarios.clave == clave).first()

