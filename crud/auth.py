from fastapi import HTTPException, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import bcrypt
from datetime import datetime, timedelta, timezone
from app.models.Usuarios import Usuarios
from app.config.security import ACCESS_TOKEN_EXPIRE_MINUTES, JWT_SECRET_KEY, JWT_ALGORITHM
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from app.database import get_db

bearer_scheme = HTTPBearer(auto_error=False)

def hash_password(password_plano: str):
    salt = bcrypt.gensalt()
    password_hash = bcrypt.hashpw(password_plano.encode('utf-8'), salt)
    return password_hash.decode('utf-8')


def verificar_password(password_plano: str, password_hash: str):
    password_hash = password_hash.replace('$2y$', '$2b$')
    return bcrypt.checkpw(
        password_plano.encode('utf-8'),
        password_hash.encode('utf-8')
    )


def crear_token(usuario: Usuarios):
    expiracion = datetime.now(timezone.utc) + timedelta(
        minutes=int(ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    payload = {
        "sub": str(usuario.id),
        "nombre": usuario.nombre,
        "rol": usuario.id_tipo_usuario,
        "exp": expiracion
    }

    token = jwt.encode(
        payload,
        JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )

    return token

def obtener_usuario_actual(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme),
    db: Session = Depends(get_db)
):
    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail={
                "error": "No autorizado",
                "mensaje": "Token JWT no enviado"
            }
        )

    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            JWT_SECRET_KEY,
            algorithms=[JWT_ALGORITHM]
        )

        usuario_id = payload.get("sub")

        if usuario_id is None:
            raise HTTPException(
                status_code=401,
                detail={
                    "error": "Token inválido",
                    "mensaje": "El token no contiene identidad de usuario"
                }
            )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail={
                "error": "Token inválido",
                "mensaje": "El token es inválido o expiró"
            }
        )

    usuario = (
        db.query(Usuarios)
        .filter(Usuarios.id == int(usuario_id))
        .first()
    )

    if not usuario:
        raise HTTPException(
            status_code=401,
            detail={
                "error": "Usuario no encontrado"
            }
        )

    return usuario

def requiere_rol(*roles_permitidos):
    def dependencia(usuario_actual: Usuarios=Depends(obtener_usuario_actual)):
        if usuario_actual.id_tipo_usuario not in roles_permitidos:
            raise HTTPException(
                status_code=403,
                detail={
                    'error': 'Acceso Denegado',
                    'mensaje': 'No tienes el rol necesitado'
                }
            )
        
        return usuario_actual
    return dependencia

