# Programa principal
# Estudiante: GUAMBA PAZTUNA IRMA PAMELA

from mascota import Mascota

# Primera mascota
mascota1 = Mascota("Princesa", "perro", 3)

# Segunda mascota
mascota2 = Mascota("Michi", "gato", 2)

print("===== PRIMERA MASCOTA =====")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("\n===== SEGUNDA MASCOTA =====")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()