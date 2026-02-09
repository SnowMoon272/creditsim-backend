# CreditSim Backend

API REST para simulación de créditos con sistema de amortización francés.

## Tecnologías

| Categoría        | Tecnología        | Versión  |
| ---------------- | ----------------- | -------- |
| Framework        | FastAPI           | ≥0.115.0 |
| ORM              | SQLAlchemy        | ≥2.0.30  |
| Base de datos    | PostgreSQL        | 14+      |
| Validación       | Pydantic          | ≥2.9.0   |
| Autenticación    | python-jose (JWT) | ≥3.3.0   |
| Hash contraseñas | passlib + bcrypt  | ≥1.7.4   |
| Testing          | pytest + httpx    | ≥8.3.0   |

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
uvicorn app.main:app --reload --port 8000
```

La API estará disponible en `http://localhost:8000`

Documentación interactiva: `http://localhost:8000/docs`

## Estructura del Proyecto

```
creditsim-backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # Punto de entrada + CORS
│   ├── config.py            # Variables de entorno
│   ├── database.py          # Conexión PostgreSQL
│   ├── models/
│   │   └── simulation.py    # Modelo de simulación
│   ├── schemas/
│   │   └── simulation.py    # Schemas Pydantic
│   ├── routers/
│   │   └── simulate.py      # Endpoint /simulate
│   └── services/
│       ├── amortization.py  # Lógica de amortización
│       └── audit.py         # Auditoría en background
├── tests/
│   └── test_amortization.py
├── requirements.txt
└── .env
```

## API Endpoints

| Método | Ruta        | Descripción         | Auth |
| ------ | ----------- | ------------------- | ---- |
| POST   | `/simulate` | Simular crédito     | ❌   |
| GET    | `/health`   | Estado del servidor | ❌   |

## Ejemplo de Uso

### Simular Crédito

```bash
curl -X POST http://localhost:8000/simulate \
  -H "Content-Type: application/json" \
  -d '{"monto": 100000, "tasa_anual": 12, "plazo_meses": 12}'
```

**Respuesta:**

```json
{
  "id": 1,
  "monto": 100000,
  "tasa_anual": 12,
  "plazo_meses": 12,
  "cuota_mensual": 8884.88,
  "total_interes": 6618.55,
  "total_pagar": 106618.55,
  "tabla_amortizacion": [
    {
      "mes": 1,
      "cuota": 8884.88,
      "interes": 1000.0,
      "capital": 7884.88,
      "saldo": 92115.12
    }
  ]
}
```

## Sistema de Amortización Francés

La API implementa el sistema francés de amortización donde:

- **Cuota fija** durante todo el préstamo
- **Interés decreciente** (se calcula sobre saldo)
- **Capital creciente** (aumenta cada mes)

Fórmula de cuota mensual:

```
M = P × [r(1+r)^n] / [(1+r)^n - 1]

Donde:
- M = Cuota mensual
- P = Monto del préstamo
- r = Tasa mensual (tasa anual / 12 / 100)
- n = Número de meses
```

## Auditoría en Background

Cada simulación se guarda en PostgreSQL y se procesa en segundo plano con:

- Delay aleatorio de 1-3 segundos
- 10% de probabilidad de fallo (simulado)
- Estado: `pending` → `success` | `failed`

## Testing

```bash
pytest tests/ -v
```

## Estado del Desarrollo

- [x] Configuración inicial (Git, .gitignore)
- [x] Entorno Python (venv, dependencias)
- [x] Base de datos PostgreSQL + SQLAlchemy
- [x] Modelo de simulación
- [x] Schemas Pydantic (request/response)
- [x] Lógica de amortización francés
- [x] Tests unitarios
- [x] Auditoría en background
- [x] API FastAPI con CORS
- [x] Endpoint /simulate funcionando

## Licencia

MIT

