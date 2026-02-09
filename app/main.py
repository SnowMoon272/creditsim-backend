"""
Punto de entrada principal de la aplicación FastAPI.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import create_tables
from app.routers import auth


# Crear instancia de FastAPI
app = FastAPI(
    title="CreditSim API",
    description="API para simulación de tabla de amortización de créditos",
    version="1.0.0"
)

# TODO: Paso 7.3 - Configurar CORS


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
# TODO: Paso 7.2 - Incluir router de simulaciones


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
