from pydantic import BaseModel, Field


class SimulationRequest(BaseModel):
    """
    Schema para solicitar una simulación de crédito.
    
    Valida que:
    - amount: Monto mayor a 0
    - annual_rate: Tasa de interés mayor a 0
    - term_months: Plazo entre 1 y 360 meses
    """
    amount: float = Field(
        ...,  # Requerido
        gt=0,
        description="Monto del crédito a solicitar",
        examples=[100000]
    )
    annual_rate: float = Field(
        ...,  # Requerido
        gt=0,
        le=100,
        description="Tasa de interés anual (ej: 12.5 para 12.5%)",
        examples=[12.5]
    )
    term_months: int = Field(
        ...,  # Requerido
        ge=1,
        le=360,
        description="Plazo del crédito en meses",
        examples=[24]
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "amount": 100000,
                "annual_rate": 12.5,
                "term_months": 24
            }
        }


class PaymentRow(BaseModel):
    """Schema para una fila de la tabla de amortización."""
    month: int
    payment: float  # Cuota mensual
    principal: float  # Abono a capital
    interest: float  # Interés del mes
    balance: float  # Saldo restante


class SimulationSummary(BaseModel):
    """Schema para el resumen de la simulación."""
    monthly_payment: float  # Cuota mensual fija
    total_payment: float  # Total a pagar
    total_interest: float  # Total de intereses


class SimulationResponse(BaseModel):
    """
    Schema para la respuesta completa de simulación.
    
    Incluye:
    - Parámetros originales
    - Resumen con totales
    - Tabla de amortización completa
    """
    amount: float
    annual_rate: float
    term_months: int
    summary: SimulationSummary
    amortization_table: list[PaymentRow]
