# Superclase (Clase Padre)
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def comer(self):
        print(f"{self.nombre} está comiendo.")


# Subclase (Clase Hija) que hereda de Animal
class Perro(Animal):
    def __init__(self, nombre, raza):
        # Llama al constructor de la clase padre para inicializar el nombre
        super().__init__(nombre)
        self.raza = raza

    # Nuevo método específico de Perro
    def ladrar(self):
        print(f"{self.nombre} de raza {self.raza} está bravo y ladrando: ¡GuauGuau!")


# Uso
mi_perro = Perro("Firulais", "Doberman")
mi_perro.comer()  # Método heredado de Animal
mi_perro.ladrar()  # Método propio de Perro