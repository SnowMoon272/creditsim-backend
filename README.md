# CreditSim Backend

API REST para simulación de créditos con sistema de amortización francés.

## Tecnologías

- **FastAPI** - Framework web moderno y de alto rendimiento
- **SQLAlchemy 2.0** - ORM para PostgreSQL
- **Pydantic** - Validación de datos
- **JWT** - Autenticación con python-jose
- **Bcrypt** - Hash seguro de contraseñas

## Requisitos

- Python 3.11+
- PostgreSQL

## Instalación

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# Instalar dependencias
pip install -r requirements.txt
```

## Configuración

Crear archivo `.env` en la raíz del proyecto:

```env
DATABASE_URL=postgresql://usuario:password@localhost:5432/creditsim
SECRET_KEY=tu_clave_secreta_aqui
```

## Ejecución

```bash
uvicorn app.main:app --reload
```

## Estructura del Proyecto

```
creditsim-backend/
├── app/
│   ├── main.py          # Punto de entrada
│   ├── config.py        # Configuración
│   ├── database.py      # Conexión a BD
│   ├── models/          # Modelos SQLAlchemy
│   ├── schemas/         # Schemas Pydantic
│   ├── routers/         # Endpoints
│   └── services/        # Lógica de negocio
├── tests/
├── requirements.txt
└── .env
```

## API Endpoints

| Método | Ruta             | Descripción         | Auth |
| ------ | ---------------- | ------------------- | ---- |
| POST   | `/auth/register` | Registro de usuario | ❌   |
| POST   | `/auth/login`    | Iniciar sesión      | ❌   |
| POST   | `/simulate`      | Simular crédito     | 🔒   |
| GET    | `/health`        | Estado del servidor | ❌   |

## Licencia

MIT

