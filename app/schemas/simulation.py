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
