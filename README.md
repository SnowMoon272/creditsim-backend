# CreditSim Backend

API REST para simulación de créditos con sistema de amortización francés.

## Tecnologías

| Categoría        | Tecnología       | Versión  |
| ---------------- | ---------------- | -------- |
| Framework        | FastAPI          | ≥0.115.0 |
| ORM              | SQLAlchemy       | ≥2.0.30  |
| Base de datos    | PostgreSQL       | -        |
| Validación       | Pydantic         | ≥2.9.0   |
| Autenticación    | python-jose      | ≥3.3.0   |
| Hash contraseñas | passlib + bcrypt | ≥1.7.4   |
| Testing          | pytest + httpx   | ≥8.3.0   |

## Requisitos

- Python 3.11+
- PostgreSQL 14+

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
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Ejecución

```bash
uvicorn app.main:app --reload
```

La API estará disponible en `http://localhost:8000`

## Estructura del Proyecto

```
creditsim-backend/
├── app/
│   ├── __init__.py
│   ├── main.py          # Punto de entrada
│   ├── config.py        # Variables de entorno
│   ├── database.py      # Conexión PostgreSQL
│   ├── models/
│   │   ├── user.py      # Modelo de usuario
│   │   └── simulation.py # Modelo de simulación
│   ├── schemas/         # Schemas Pydantic
│   ├── routers/         # Endpoints
│   └── services/        # Lógica de negocio
├── tests/
├── requirements.txt
└── .env
```

## Modelos de Base de Datos

### User

| Campo           | Tipo     | Descripción         |
| --------------- | -------- | ------------------- |
| id              | Integer  | PK, autoincremental |
| email           | String   | Único, indexado     |
| hashed_password | String   | Hash bcrypt         |
| is_active       | Boolean  | Estado del usuario  |
| created_at      | DateTime | Fecha de creación   |

### Simulation

| Campo           | Tipo     | Descripción         |
| --------------- | -------- | ------------------- |
| id              | Integer  | PK, autoincremental |
| user_id         | Integer  | FK → users.id       |
| amount          | Float    | Monto del crédito   |
| annual_rate     | Float    | Tasa anual (%)      |
| term_months     | Integer  | Plazo en meses      |
| monthly_payment | Float    | Cuota mensual       |
| total_interest  | Float    | Total intereses     |
| created_at      | DateTime | Fecha de simulación |

## API Endpoints

| Método | Ruta             | Descripción         | Auth |
| ------ | ---------------- | ------------------- | ---- |
| POST   | `/auth/register` | Registro de usuario | ❌   |
| POST   | `/auth/login`    | Iniciar sesión      | ❌   |
| POST   | `/simulate`      | Simular crédito     | 🔒   |
| GET    | `/health`        | Estado del servidor | ❌   |

## Estado del Desarrollo

- [x] Configuración inicial (Git, .gitignore)
- [x] Entorno Python (venv, dependencias)
- [x] Modelos de base de datos (User, Simulation)
- [ ] Sistema de autenticación JWT
- [ ] Lógica de amortización
- [ ] Endpoints API

## Licencia

MIT

