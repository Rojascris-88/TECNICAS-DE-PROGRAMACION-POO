class Gato:
    def sonido(self):
        return "Miau"


class Pato:
    def sonido(self):
        return "Quack"


class Vaca:
    def sonido(self):
        return "Muu"


# Función que acepta cualquier objeto que tenga el método 'sonido()'
def hacer_sonido(animal):
    print(f"El animal dice: {animal.sonido()}")


# Uso
gato = Gato()
pato = Pato()
vaca = Vaca()

# La función 'hacer_sonido' funciona con todos, demostrando polimorfismo
hacer_sonido(gato)
hacer_sonido(pato)
hacer_sonido(vaca)