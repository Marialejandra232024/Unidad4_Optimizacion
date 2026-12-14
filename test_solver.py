
import pytest
import math
from solver import resolver_modelo

# Prueba 1: precision de numeros decimales
def test_precision_decimal():
    resultado = 0.1 + 0.2
    assert resultado == pytest.approx(0.3)

# Prueba 2: comparacion con tolerancia
def test_comparacion_con_tolerancia():
    assert math.isclose(0.1 + 0.2, 0.3)

# Prueba 3: comprobar la solucion del solver
def test_solver_encuentra_solucion():
    resultado = resolver_modelo()

    assert resultado.success
    assert resultado.x == pytest.approx([3, 2])
    assert -resultado.fun == pytest.approx(23)

# Prueba 4: comprobar las restricciones
def test_restricciones_del_modelo():
    resultado = resolver_modelo()

    x1, x2 = resultado.x

    assert x1 + x2 <= 5 + 1e-7
    assert 2*x1 + x2 <= 8 + 1e-7
