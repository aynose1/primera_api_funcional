from fastapi import FastAPI, Request
import uvicorn

# Es muy importante importar todos los modelos para
# que se puedan crear en la base de datos
from app.database import engine, Base
from app.models.Usuarios import Usuarios
from app.models.Salas import Salas
from app.models.Reservas import Reservas
from app.models.TiposUsuarios import TiposUsuarios
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse
from app.routers import usuarios, salas, reservas, tipos_usuarios, auth, perfil
from app.config.security import limiter

"""
Pasos para la creación de una API:
1. Modelos
2. Schemas
3. CRUD
"""

app = FastAPI(
    title='Seguridad Informática',
    description='Práctica de Seguridad Informática'    ,
    version='1.0.0'
)

Base.metadata.create_all(bind=engine)

@app.get('/')
async def root():
    return {'message': 'Hola mundo'}

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={
            'error': 'Demasiadas solicitudes',
            'mensaje': 'Has excedido el límite permitido. Intenta más tarde.',
            'detalle': str(exec.detail)
        }
    )

app.include_router(usuarios.router)
app.include_router(salas.router)
app.include_router(reservas.router)
app.include_router(tipos_usuarios.router)
app.include_router(perfil.router)
app.include_router(auth.router)

if __name__ == '__main__':
    uvicorn.run('main:app', reload=True)