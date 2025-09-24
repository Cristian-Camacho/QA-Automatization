import pytest
import CalculadoraSimple

def test_Sumar():
    assert CalculadoraSimple.sumar(2, 4) == 6

def test_Dividir_Por_Cero():
    with pytest.raises(ValueError):
        CalculadoraSimple.dividir(20,0)

@pytest.mark.parametrize("a,b,target",[
    (8,2,10), # Positivos
    (-5,-4,-9), # Negativos
    (0,0,0) # Ceros
])

def test_sumar_varios(a,b,target):
    assert CalculadoraSimple.sumar(a,b) == target

def test_restar_fixture(numeros):
    a,b = numeros
    assert CalculadoraSimple.restar(a,b) == 0

