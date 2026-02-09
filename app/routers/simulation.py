"""
Router para endpoints de simulación de crédito.
"""
from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.simulation import Simulation
from app.schemas.simulation import SimulationRequest, SimulationResponse
from app.services.auth import get_current_user
from app.services.amortization import calculate_monthly_payment, generate_amortization_table
from app.services.audit import audit_simulation


router = APIRouter()


@router.post("/simulate", response_model=SimulationResponse)
def simulate_credit(
    request: SimulationRequest,
    background_tasks: BackgroundTasks,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Calcula tabla de amortización de crédito (REQUIERE AUTENTICACIÓN).
    
    Este endpoint está protegido con JWT. El usuario debe estar autenticado.
    
    Flujo:
    1. Valida datos de entrada (Pydantic lo hace automáticamente)
    2. Calcula cuota mensual
    3. Genera tabla de amortización completa
    4. Guarda simulación en DB vinculada al usuario
    5. Programa auditoría en background
    6. Retorna resultado inmediatamente al cliente
    
    Args:
        request: Datos del crédito (monto, tasa, plazo)
        background_tasks: Sistema de tareas en background de FastAPI
        current_user: Usuario autenticado (inyectado por Depends)
        db: Sesión de base de datos
        
    Returns:
        SimulationResponse con tabla de amortización completa
    """
    # 1. Calcular cuota mensual
    monthly_payment = calculate_monthly_payment(
        request.amount,
        request.annual_rate,
        request.term_months
    )
    
    # 2. Generar tabla de amortización completa
    amortization_data = generate_amortization_table(
        request.amount,
        request.annual_rate,
        request.term_months
    )
    
    # 3. Guardar simulación en base de datos vinculada al usuario
    new_simulation = Simulation(
        amount=request.amount,
        annual_rate=request.annual_rate,
        term_months=request.term_months,
        monthly_payment=monthly_payment,
        user_id=current_user.id,  # Vinculamos al usuario autenticado
        audit_status="pending"  # Estado inicial
    )
    db.add(new_simulation)
    db.commit()
    db.refresh(new_simulation)
    
    # 4. Programar auditoría en background (NO bloquea la respuesta)
    background_tasks.add_task(audit_simulation, new_simulation.id, db)
    
    # 5. Retornar respuesta inmediata al cliente
    return SimulationResponse(
        amount=request.amount,
        annual_rate=request.annual_rate,
        term_months=request.term_months,
        amortization_table=amortization_data["amortization_table"],
        summary=amortization_data["summary"]
    )
