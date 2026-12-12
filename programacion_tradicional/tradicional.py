# Tarea Semana 3
# Programación Tradicional
# Estudiante: GUAMBA PAZTUNA IRMA PAMELA

# Función para registrar una mascota
def registrar_mascota():

    print("===== REGISTRO DE MASCOTAS =====")

    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    # Validar que la edad sea un número válido
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Ingrese un número entero válido.")

    return nombre, especie, edad


# Función para mostrar los datos
def mostrar_mascota(nombre, especie, edad):

    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad, "años")


# Programa principal
nombre, especie, edad = registrar_mascota()

mostrar_mascota(nombre, especie, edad)

