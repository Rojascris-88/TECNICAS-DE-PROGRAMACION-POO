class CuentaBancaria:
    def __init__(self, saldo_inicial):
        # Atributo 'privado' (mediante convención __)
        self.__saldo = saldo_inicial
        print(f"Cuenta creada con saldo inicial: {self.__saldo}")

    # Método público para depositar
    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad
            print(f"Depósito de {cantidad}. Nuevo saldo: {self.__saldo}")
        else:
            print("El monto de depósito debe ser positivo.")

    # Método público (getter) para acceder al saldo de forma controlada
    def consultar_saldo(self):
        # El acceso a los datos internos (el saldo) se hace a través de este método
        return self.__saldo

# Uso
cuenta = CuentaBancaria(100)
cuenta.depositar(50)
print(f"El saldo es: {cuenta.consultar_saldo()}")

# Intento de acceder directamente (sigue siendo posible, pero desaconsejado)
# print(cuenta.__saldo) # Esto generaría un error de AttributeError
# Sin embargo, se puede acceder usando el nombre "modificado":
# print(cuenta._CuentaBancaria__saldo)