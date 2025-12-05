# Importamos ABC (Clase Base Abstracta) y abstractmethod de la librería abc
from abc import ABC, abstractmethod

# Clase base abstracta
class Vehiculo(ABC):

    def encender(self):
        print("El vehículo ha encendido.")

    @abstractmethod
    def manejar(self):
        pass  # No tiene implementación aquí, solo define el contrato

# Clase concreta que implementa la abstracción
class Carro(Vehiculo):

    def manejar(self):
        # El usuario solo necesita saber que puede conducir, no cómo funciona el motor
        print("Carro manejando con 4 ruedas y un motor eléctrico.")

# Uso
mi_carro = Carro()
mi_carro.encender()
mi_carro.manejar()