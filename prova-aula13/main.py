class ContaBancaria:
    def __init__(self, saldo, titular):
        self._saldo = saldo
        self._titular = titular

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f"Depósito de R${valor:.2f} realizado com sucesso!")
        else:
            print("Valor de depósito deve ser positivo!")

    def sacar(self, valor):
        if valor > 0:
            if valor <= self._saldo:
                self._saldo -= valor
                print(f"Saque de R${valor:.2f} realizado com sucesso!")
            else:
                print("Saldo insuficiente!")
        else:
            print("Valor de saque deve ser positivo!")
    
    def exibir_saldo(self):
        print(f"Saldo atual: R${self._saldo:.2f}")


# Testando
conta1 = ContaBancaria(500, "Igor")
print(f"Titular: {conta1._titular}")
conta1.exibir_saldo()

valor_deposito = float(input("Digite o valor a ser depositado: "))
conta1.depositar(valor_deposito)
conta1.exibir_saldo()

valor_saque = float(input("Digite o valor a ser sacado: "))
conta1.sacar(valor_saque)
conta1.exibir_saldo()