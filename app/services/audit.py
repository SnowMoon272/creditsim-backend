"""
Servicio de auditoría en background.
Simula envío a sistema externo de auditoría.
"""
import time
import random
from sqlalchemy.orm import Session
from app.models.simulation import Simulation


def audit_simulation(simulation_id: int, db: Session) -> None:
    """
    Simula auditoría externa de una simulación.
    
    Esta función se ejecuta en BACKGROUND después de responder al cliente.
    Simula:
    - Delay aleatorio (1-3 segundos) para simular latencia de red
    - 10% probabilidad de fallo para casos reales
    - Actualiza el estado en la base de datos
    
    Args:
        simulation_id: ID de la simulación a auditar
        db: Sesión de base de datos
    """
    try:
        # Simular latencia de red del sistema externo (1-3 segundos)
        delay = random.uniform(1.0, 3.0)
        time.sleep(delay)
        print(f"⏱️  Auditoría tardó {delay:.2f} segundos")
        
        # Simular 10% de probabilidad de fallo de auditoría
        if random.random() < 0.10:  # 10% de probabilidad
            raise Exception("Sistema de auditoría externo no disponible")
        
        # Buscar la simulación en la base de datos
        simulation = db.query(Simulation).filter(Simulation.id == simulation_id).first()
        
        if not simulation:
            print(f"⚠️  Simulación {simulation_id} no encontrada para auditar")
            return
        
        # Simular envío exitoso a sistema de auditoría externo
        simulation.audit_status = "approved"
        db.commit()
        
        print(f"✅ Auditoría completada para simulación {simulation_id}")
        
    except Exception as e:
        print(f"❌ Error en auditoría de simulación {simulation_id}: {str(e)}")
        
        # Intentar marcar como fallida en la base de datos
        try:
            simulation = db.query(Simulation).filter(Simulation.id == simulation_id).first()
            if simulation:
                simulation.audit_status = "failed"
                db.commit()
        except:
            pass  # Si falla el rollback, solo logueamos
