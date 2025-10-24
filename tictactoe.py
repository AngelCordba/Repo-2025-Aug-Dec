from time import sleep
import random


cuadros = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]



print("Bienvenido a Tic Tac Toe!")
print("Usted jugara contra la maquina!")
print("Empieza usted primero, luego la maquina escogera un cuadro al hazar!")

ganador = "nulo"

contadorO = 0
contadorX = 0
turno = 1

condiciones = [6, 12, 15, 18, 24]

while ganador == "nulo":
    print(cuadros[0], " | ", cuadros[1], " | ", cuadros[2])
    print("--------------")
    print(cuadros[3], " | ", cuadros[4], " | ", cuadros[5])
    print("--------------")
    print(cuadros[6], " | ", cuadros[7], " | ", cuadros[8])
    print("")
    print("Jugador = O, Maquina = X")
    
    opcion = input("Escoja su siguiente movimiento (escriba un numero): ")
    if opcion not in cuadros:
        print("Opción no valida.")
    else:
        opcion = int(opcion) - 1
        if cuadros[opcion] != "O" and cuadros[opcion] != "X":
            cuadros[opcion] = "O"
            contadorO += opcion + 1
            turno += 1

            if turno <= 10:
                if turno >= 6 and contadorO not in condiciones or turno < 6:
                    print("La maquina esta pensando...")
                    bandera = False
                    while bandera == False:
                        opt = random.choice(cuadros)
                        if opt != "O" and opt != "X":
                            opt = int(opt) - 1
                            cuadros[opt] = "X"
                            contadorX += opt + 1
                            turno += 1
                            bandera = True
                    sleep(3)
        else:
            print("Opción no valida.")
            
    if turno >= 6:
        if contadorO in condiciones:
            print(cuadros[0], " | ", cuadros[1], " | ", cuadros[2])
            print("--------------")
            print(cuadros[3], " | ", cuadros[4], " | ", cuadros[5])
            print("--------------")
            print(cuadros[6], " | ", cuadros[7], " | ", cuadros[8])
            print("")
            print("Jugador = O, Maquina = X")
            ganador = "El jugador"
        elif contadorX in condiciones:
            print(cuadros[0], " | ", cuadros[1], " | ", cuadros[2])
            print("--------------")
            print(cuadros[3], " | ", cuadros[4], " | ", cuadros[5])
            print("--------------")
            print(cuadros[6], " | ", cuadros[7], " | ", cuadros[8])
            print("")
            print("Jugador = O, Maquina = X")
            ganador = "La maquina"
        elif turno >= 9:
            print(cuadros[0], " | ", cuadros[1], " | ", cuadros[2])
            print("--------------")
            print(cuadros[3], " | ", cuadros[4], " | ", cuadros[5])
            print("--------------")
            print(cuadros[6], " | ", cuadros[7], " | ", cuadros[8])
            print("")
            print("Jugador = O, Maquina = X")
            ganador = "Es un empate"


print("El ganador es...")
sleep(3)
print(ganador, "!!!")