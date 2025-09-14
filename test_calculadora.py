import pytest
from calculadora import Calculadora, OperacaoInvalida

@pytest.fixture
def calc():
    """Retorna uma instância da Calculadora."""
    return Calculadora()

def test_soma(calc):
    """Caso de Teste 1: Testa a operação de soma."""
    resultado = calc.calcular(5, 3, 'soma')
    assert resultado == 8

def test_subtracao(calc):
    """Caso de Teste 2: Testa a operação de subtração."""
    resultado = calc.calcular(10, 20, 'subtracao')
    assert resultado == -10

def test_multiplicacao(calc):
    """Caso de Teste 3: Testa a operação de multiplicação."""
    resultado = calc.calcular(7, 0, 'multiplicacao')
    assert resultado == 0

def test_divisao(calc):
    """Caso de Teste 4: Testa a operação de divisão válida."""
    resultado = calc.calcular(10, 2, 'divisao')
    assert resultado == 5

def test_divisao_por_zero_lanca_excecao(calc):
    """Caso de Teste 5: Testa se a divisão por zero lança OperacaoInvalida."""
    with pytest.raises(OperacaoInvalida) as excinfo:
        calc.calcular(5, 0, 'divisao')
    # Verifica se a mensagem de erro está correta
    assert "Não é possível dividir por zero." in str(excinfo.value)

def test_operacao_desconhecida_lanca_excecao(calc):
    """Caso de Teste 6: Testa se uma operação desconhecida lança ValueError."""
    with pytest.raises(ValueError) as excinfo:
        calc.calcular(2, 3, 'potencia')
    # Verifica a mensagem da exceção
    assert "Operação desconhecida: potencia" in str(excinfo.value)