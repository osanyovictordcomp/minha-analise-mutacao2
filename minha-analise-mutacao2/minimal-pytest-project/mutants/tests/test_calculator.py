import pytest
import mymath.calculator

from mymath.calculator import add, div, filesum, fileconcat, approx_eq, mult, eps


# Simple tests
# ----------------------------------------------------
def test_add():
    assert add(1, 2) == 3
    
def test_div():
    assert div(4, 2) == 2
    assert div(0, 2) == 0

    
# Catching exceptions
# ------------------------------------------------------------------------------
def test_div_by_zero():
    with pytest.raises(ValueError) as ex:
        div(1, 0)
    assert str(ex.value) == 'Cannot divide by zero!'


# Tests organized in class
# ------------------------------------------------------------------------------
class TestCalculator:

    def test_add(self):
        assert add(1, 2) == 3

    def test_add_zero(self):
        assert add(0, 0) == 0
        assert add(1, 0) == 1
        assert add(0, 2) == 2

    def test_div(self):
        assert div(4, 2) == 2


# Fixtures
# ------------------------------------------------------------------------------
@pytest.fixture(scope="function")
def numbers_file():
    f = open("tests/data/numbers.txt")

    def fin():
        f.close()
    return f


def test_filesum(numbers_file):
    assert filesum(numbers_file) == 6


def test_fileconcat(numbers_file):
    assert fileconcat(numbers_file) == 123


# Monkey patching, Mocking
# ------------------------------------------------------------------------------
def test_approx_eq(monkeypatch):
    def mock_eps(machine):
        return 2
        
    assert approx_eq(1, 1)
    #monkeypatch.setattr(mymath.calculator, 'eps', mock_eps)
    monkeypatch.setattr('mymath.calculator.eps', mock_eps)
    assert approx_eq(1, 2)

def test_mult():
    """Testa a funcionalidade básica da multiplicação."""
    assert mymath.calculator.mult(2, 3) == 6

def test_mult_by_zero():
    """Testa se a multiplicação por zero resulta em zero."""
    assert mymath.calculator.mult(5, 0) == 0
    assert mymath.calculator.mult(0, 5) == 0 
    
def test_approx_eq_false(monkeypatch):
    """Testa um caso onde os números não são aproximadamente iguais."""
    def mock_eps(machine):
        return 0.1
    
    monkeypatch.setattr('mymath.calculator.eps', mock_eps)
    assert not approx_eq(1, 1.2)   

def test_eps_logic():
    """Testa a lógica if/else da função eps."""
    assert eps('x86') == 1e-5
    assert eps('outro_sistema') == 1e-8

def test_approx_eq_logic(monkeypatch):
    """Testa a lógica e os limites de approx_eq."""
    # Cenário 1: Teste com epsilon controlado
    def mock_eps(machine):
        return 0.1
    monkeypatch.setattr('mymath.calculator.eps', mock_eps)

    assert approx_eq(1, 1.05)  # Deve ser VERDADEIRO (diferença < 0.1)
    assert not approx_eq(1, 1.1)   # Deve ser FALSO (diferença == 0.1)
    assert not approx_eq(1, 1.2)   # Deve ser FALSO (diferença > 0.1)

    # Cenário 2: Teste com o epsilon real para garantir a cobertura
    # Restaurar a função original para este teste
    monkeypatch.undo()
    e = eps('x86')
    assert approx_eq(1, 1 + e/2)  # Deve ser VERDADEIRO
    assert not approx_eq(1, 1 + e)    # Deve ser FALSO