import operator

class OperacaoInvalida(Exception):
    pass

class Calculadora:

    def calcular(self, a, b, operacao):
        operacoes = {
            'soma': operator.add,
            'subtracao': operator.sub,
            'multiplicacao': operator.mul,
            'divisao': operator.truediv
        }

        if operacao not in operacoes:
            raise ValueError(f"Operação desconhecida: {operacao}")

        if operacao == 'divisao' and b == 0:
            raise OperacaoInvalida("Não é possível dividir por zero.")

        return operacoes[operacao](a, b)