# Programación Orientada a Objetos
# Estudiante: GUAMBA PAZTUNA IRMA PAMELA

class Mascota:

    # Constructor
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Mostrar información
    def mostrar_informacion(self):
         print("Nombre:", self.nombre)
         print("Especie:", self.especie)
         print("Edad:", self.edad, "años")

    # Mostrar sonido
    def hacer_sonido(self):

        if self.especie.lower() == "perro":
             print("Sonido: Guau, guau")

        elif self.especie.lower() == "gato":
            print("Sonido: Miau, miau")

        else:
            print("Sonido de la mascota")         
