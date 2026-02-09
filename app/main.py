"""
Punto de entrada principal de la aplicación FastAPI.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import create_tables
from app.routers import auth, simulation
from app.config import settings


# Crear instancia de FastAPI
app = FastAPI(
    title="CreditSim API",
    description="API para simulación de tabla de amortización de créditos",
    version="1.0.0"
)

# Configurar CORS para permitir peticiones desde el frontend
# Los orígenes permitidos vienen de la variable de entorno CORS_ORIGINS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,  # Lee desde .env
    allow_credentials=True,
    allow_methods=["*"],  # Permitir todos los métodos (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],  # Permitir todos los headers (Authorization, Content-Type, etc.)
)


# Evento de inicio: crear tablas en la base de datos
@app.on_event("startup")
async def startup_event():
    """
    Se ejecuta al iniciar el servidor.
    Crea todas las tablas si no existen.
    """
    create_tables()
    print("✅ Base de datos inicializada")


# Incluir routers
app.include_router(auth.router, prefix="/auth", tags=["Autenticación"])
app.include_router(simulation.router, prefix="", tags=["Simulación"])


# Endpoint de prueba
@app.get("/")
async def root():
    """Endpoint de bienvenida"""
    return {
        "message": "CreditSim API",
        "version": "1.0.0",
        "docs": "/docs"
    }


# Endpoint de health check
@app.get("/health")
async def health():
    """Endpoint para verificar que el servidor está funcionando"""
    return {"status": "ok"}
