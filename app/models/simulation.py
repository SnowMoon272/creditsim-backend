from datetime import datetime
from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class Simulation(Base):
    """Modelo para guardar simulaciones de crédito."""
    
    __tablename__ = "simulations"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Parámetros de la simulación
    amount = Column(Float, nullable=False)  # Monto del crédito
    annual_rate = Column(Float, nullable=False)  # Tasa anual (ej: 12.5)
    term_months = Column(Integer, nullable=False)  # Plazo en meses
    
    # Resultado calculado
    monthly_payment = Column(Float, nullable=False)  # Cuota mensual
    
    # Estado de auditoría
    audit_status = Column(String, default="pending")  # pending, approved, failed
    
    # Relación con usuario
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    user = relationship("User", backref="simulations")
    
    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Simulation ${self.amount} - {self.term_months} meses>"
