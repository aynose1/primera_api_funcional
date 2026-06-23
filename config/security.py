import os
from pathlib import Path
from fastapi import Header, HTTPException
from dotenv import load_dotenv
from slowapi import Limiter
from slowapi.util import get_remote_address

base_dir = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=base_dir / '.env')

"""
pwd_context = CryptContext(
    schemes=['bycrypt'],
    deprecated='auto'
)
"""

API_KEY_VALIDA = os.getenv('API_KEY')
ACCESS_TOKEN_EXPIRE_MINUTES = os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES')
JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY')
JWT_ALGORITHM = os.getenv('JWT_ALGORITHM')

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=['100/minute'],
    storage_uri='memory://'
)



def validar_api_key(x_api_key: str | None = Header(default=None)):
    if x_api_key != API_KEY_VALIDA:
        raise HTTPException(
            status_code=401,
            detail={
                "error": "No autorizado",
                "mensaje": "API Key inválida o no enviada"
            }
        )
    return True