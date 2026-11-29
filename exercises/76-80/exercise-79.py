"""
REPRESENTA UNA CUENTA BANCARIA CON DEPÓSITO Y RETIRO.
DEBE HABER UN TITULAR Y UN SALDO.

REPRESENTS A BANK ACCOUNT WITH DEPOSIT AND WITHDRAWAL.
IT MUST HAVE AN ACCOUNT HOLDER AND A BALANCE.
"""


class Cuenta:

    def __init__(self, titular, saldo):

        # Validación del saldo inicial -> Initial balance validation
        if saldo < 0:
            raise ValueError("El saldo inicial no puede ser negativo -> Initial balance cannot be negative.")

        self._titular = titular
        self._saldo = saldo

    # Método para depositar dinero -> Method to deposit money
    def depositar(self, cantidad):

        # Validar que la cantidad sea mayor que cero -> Validate amount is greater than zero
        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero -> Amount must be greater than zero.")
            return

        # Incrementar el saldo de la cuenta -> Increase account balance
        self._saldo += cantidad
        print("Se depositó / Deposited:", cantidad)

    # Método para retirar dinero -> Method to withdraw money
    def retirar(self, cantidad):

        # Validar que la cantidad sea mayor que cero -> Validate amount is greater than zero
        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero -> Amount must be greater than zero.")
            return

        # Validar que exista saldo suficiente -> Validate sufficient balance exists
        if cantidad > self._saldo:
            print("Saldo insuficiente -> Insufficient funds.")
            return

        # Disminuir el saldo de la cuenta -> Decrease account balance
        self._saldo -= cantidad
        print("Se retiró / Withdrew:", cantidad)

    # Mostrar datos de la cuenta -> Show account data
    def mostrar(self):
        print(self.__dict__)


# Instanciación de la clase Cuenta -> Instantiation of Cuenta class
cuenta1 = Cuenta("Rodríguez", 200000)

cuenta1.mostrar()
cuenta1.depositar(800000)
cuenta1.mostrar()
cuenta1.retirar(500000)
cuenta1.mostrar()
