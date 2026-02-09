"""
Tests unitarios para el servicio de amortización.

Ejecutar con: pytest tests/test_amortization.py -v
"""
import pytest
from app.services.amortization import calculate_monthly_payment, generate_amortization_table


class TestCalculateMonthlyPayment:
    """Tests para la función calculate_monthly_payment."""
    
    def test_basic_calculation(self):
        """Test con valores estándar: $100,000 al 12% en 24 meses."""
        result = calculate_monthly_payment(100000, 12, 24)
        # Valor esperado calculado manualmente
        assert result == 4707.35
    
    def test_zero_interest_rate(self):
        """Test con tasa 0% - debería ser división simple."""
        result = calculate_monthly_payment(12000, 0, 12)
        assert result == 1000.0  # 12000 / 12
    
    def test_short_term(self):
        """Test con plazo corto: 6 meses."""
        result = calculate_monthly_payment(10000, 12, 6)
        assert result == 1725.48
    
    def test_long_term(self):
        """Test con plazo largo: 360 meses (30 años)."""
        result = calculate_monthly_payment(200000, 6, 360)
        assert result == 1199.10


class TestGenerateAmortizationTable:
    """Tests para la función generate_amortization_table."""
    
    def test_table_length(self):
        """La tabla debe tener tantas filas como meses."""
        result = generate_amortization_table(100000, 12, 24)
        assert len(result["amortization_table"]) == 24
    
    def test_last_balance_is_zero(self):
        """El saldo del último mes debe ser 0."""
        result = generate_amortization_table(100000, 12, 24)
        last_row = result["amortization_table"][-1]
        assert last_row["balance"] == 0
    
    def test_summary_values(self):
        """Verificar valores del resumen."""
        result = generate_amortization_table(100000, 12, 24)
        summary = result["summary"]
        
        assert summary["monthly_payment"] == 4707.35
        assert summary["total_payment"] == 112976.40  # 4707.35 × 24
        # Total interest = total_payment - principal
        assert summary["total_interest"] > 0
    
    def test_first_month_interest(self):
        """El interés del primer mes se calcula sobre el monto total."""
        result = generate_amortization_table(100000, 12, 24)
        first_row = result["amortization_table"][0]
        
        # Interés mes 1 = 100000 × (12/12/100) = 1000
        assert first_row["interest"] == 1000.0
        assert first_row["month"] == 1
    
    def test_payment_equals_principal_plus_interest(self):
        """En cada fila: payment = principal + interest."""
        result = generate_amortization_table(100000, 12, 24)
        
        for row in result["amortization_table"]:
            calculated = row["principal"] + row["interest"]
            assert abs(row["payment"] - calculated) < 0.02  # Tolerancia por redondeo
    
    def test_balance_decreases(self):
        """El saldo debe disminuir cada mes."""
        result = generate_amortization_table(100000, 12, 24)
        table = result["amortization_table"]
        
        previous_balance = 100000
        for row in table:
            assert row["balance"] < previous_balance
            previous_balance = row["balance"]
