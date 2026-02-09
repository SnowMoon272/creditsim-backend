"""
Servicio de cálculo de amortización - Sistema Francés.

El Sistema Francés se caracteriza por cuotas fijas durante todo el préstamo.
"""


def calculate_monthly_payment(
    principal: float,
    annual_rate: float,
    term_months: int
) -> float:
    """
    Calcula la cuota mensual usando el Sistema Francés.
    
    Fórmula: M = P × [r(1+r)^n] / [(1+r)^n - 1]
    
    Args:
        principal: Monto del préstamo
        annual_rate: Tasa de interés anual (ej: 12.5 para 12.5%)
        term_months: Plazo en meses
        
    Returns:
        Cuota mensual fija
        
    Example:
        >>> calculate_monthly_payment(100000, 12, 24)
        4707.35
    """
    # Convertir tasa anual a tasa mensual decimal
    # 12.5% anual → 12.5/12/100 = 0.0104167 mensual
    monthly_rate = annual_rate / 12 / 100
    
    # Caso especial: si la tasa es 0, es división simple
    if monthly_rate == 0:
        return principal / term_months
    
    # Fórmula del Sistema Francés
    # M = P × [r(1+r)^n] / [(1+r)^n - 1]
    power = (1 + monthly_rate) ** term_months
    monthly_payment = principal * (monthly_rate * power) / (power - 1)
    
    # Redondear a 2 decimales
    return round(monthly_payment, 2)


def generate_amortization_table(
    principal: float,
    annual_rate: float,
    term_months: int
) -> dict:
    """
    Genera la tabla de amortización completa.
    
    Args:
        principal: Monto del préstamo
        annual_rate: Tasa de interés anual (ej: 12.5 para 12.5%)
        term_months: Plazo en meses
        
    Returns:
        Diccionario con summary y amortization_table
    """
    monthly_rate = annual_rate / 12 / 100
    monthly_payment = calculate_monthly_payment(principal, annual_rate, term_months)
    
    balance = principal
    table = []
    total_interest = 0
    
    for month in range(1, term_months + 1):
        # Interés del mes = saldo × tasa mensual
        interest = round(balance * monthly_rate, 2)
        
        # Capital = cuota - interés
        principal_payment = round(monthly_payment - interest, 2)
        
        # Nuevo saldo
        balance = round(balance - principal_payment, 2)
        
        # Ajustar último mes para evitar saldo negativo por redondeo
        if month == term_months:
            balance = 0
        
        total_interest += interest
        
        table.append({
            "month": month,
            "payment": monthly_payment,
            "principal": principal_payment,
            "interest": interest,
            "balance": max(balance, 0)  # Nunca negativo
        })
    
    total_payment = round(monthly_payment * term_months, 2)
    
    return {
        "summary": {
            "monthly_payment": monthly_payment,
            "total_payment": total_payment,
            "total_interest": round(total_interest, 2)
        },
        "amortization_table": table
    }
