from time import sleep
import random

Palabras = ["murcielago", "codigo", "python", "trabajo", "javascript", "gallina", "pozole"]

Intentos = 6

print("Bienvendio al juego del ahorcado!")
sleep(1)
print("Se escogera una palabra al azar y usted tiene que adivinarla!")
sleep(1)
print("Tiene 6 intentos para adivinar, de lo contrario, perdera!")
sleep(1)
print("Buena suerte!")

Palabra = "Nada"

Palabra = random.choice(Palabras)

#print("La Palabra es: ", Palabra) # Linea para visualizar la palabra seleccionada (NO SE DEVE MOSTRAR AL USUARIO)

NumLetras = len(Palabra)

Respuesta = ""

while NumLetras > 0:
    Respuesta += "_"
    NumLetras -= 1

while Intentos > 0:
    print("Tiene ", Intentos, " intentos!")
    print(" ".join(list(Respuesta)))
    print("")
    
    Letra = input("Ingrese una letra: ")
    Letra = Letra[0]
    if Letra.lower() not in Palabra:
        Intentos -= 1
        print("No se encontro la letra ", Letra, " en la palabra.")
    else:
        copyResp = Palabra
        laBandera = False
        while laBandera == False:
            if copyResp.find(Letra) != -1:
                #print(copyResp.find(Letra)) # Cosa usada para hacer debug.
                PosLetra = copyResp.find(Letra)
                Respuesta = list(Respuesta)
                Respuesta[PosLetra] = Letra
                Respuesta = "".join(Respuesta)

                copyResp = list(copyResp)
                copyResp[PosLetra] = "_"
                copyResp = "".join(copyResp)
            else:
                laBandera = True
            
        
    if Respuesta == Palabra:
        break

if Intentos > 0:
    print("Felicidades! la palabra era: ", Palabra)
    print("Ha ganado con ", Intentos, " intentos restantes!")
else:
    print("Que lástima, ha fallado!")
    print("Mejor suerte para la próxima!")
