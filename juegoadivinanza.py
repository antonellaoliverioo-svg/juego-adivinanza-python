from operator import truediv
import random
from ssl import ALERT_DESCRIPTION_PROTOCOL_VERSION


numero_secreto = random.randint(0,101)
adivinado = False

print ("bienvenido al juego de adivinar el numero secreto")

while not adivinado:
    entrada = input("introduce un numero del 1 al 100: ")
    numero = int (entrada)

    if numero == numero_secreto:
        print("felicidades has adivinado el numero secreto!")
        adivinado = True

    elif numero < numero_secreto:
        print ("el numero es mayor al ingresado")
    
    else:
        print ("el numero es menor al ingresado")

