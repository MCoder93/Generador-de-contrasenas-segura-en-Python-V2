"🐺 Proyecto en Python: Generador de contraseñas seguras"

# La función de este código es generar contraseñas seguras mediante una longitud especificada por el usuario.
# En esta nueva versión llamada V2, se ha añadido un bucle que permite al usuario generar múltiples contraseñas sin tener que reiniciar el programa.

import string
import random

caracteres = string.ascii_letters + string.digits + string.punctuation

print("¡Bienvenido! al sistema de Generador de contraseñas. \n")

while True:
    longitud = int(input("Ingrese la longitud de la contraseña: "))
    contrasena = "".join(random.choice(caracteres) for i in range(longitud))
    print("La contraseña generada es: " + contrasena)

    opcion = input("¿Desea generar otra contraseña? (s/n): ").strip().lower()
    if opcion != "s":
        print("Programa finalizado.")
        break

print("\n¡Gracias por usar el Generador de contraseñas seguras! By:MBusterCodeWolf-DevOps93🐺")

