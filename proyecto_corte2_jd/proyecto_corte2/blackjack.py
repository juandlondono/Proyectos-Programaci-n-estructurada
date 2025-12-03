import random

# Funciones para sacar cartas
def sacar_carta_jugador():
    carta = random.randint(1, 13)

    if carta == 1:  # As
        print("Te salió un As")
        valor = int(input("¿Quieres que valga 1 o 11?: "))
        carta = valor
        if valor != 1 and valor != 11:  # validación
            print("Valor no válido, se tomará como 11")
            valor = 11
            carta = valor
    
    elif carta >= 11:  # J, Q, K
        carta = 10   
    print("Has sacado" , carta)
    return carta

def sacar_carta_dealer(total_actual):
    carta = random.randint(1, 13)

    if carta == 1:  # As
        if total_actual + 11 <= 21:
            carta = 11
            
        else:
            carta = 1
            
    elif carta >= 11:  # J, Q, K
        carta = 10
    print("El dealer ha sacado: " , carta)
    return carta

# Turno del jugador
def turno_jugador():
    carta1 = sacar_carta_jugador()
    carta2 = sacar_carta_jugador()
    total_jugador = carta1 + carta2
    print("\nTus cartas suman:", total_jugador)

    while total_jugador < 21:
        decision = input("¿Quieres otra carta? (Ingrese 1 para pedir una carta o cualquier otra tecla para plantarse): ")
        if decision == "1":
            nueva_carta = sacar_carta_jugador()
            total_jugador +=  nueva_carta
            print("Sacaste:", nueva_carta, "=> Nuevo total:", total_jugador)
        else:
            break   
    return total_jugador

# Turno del dealer
def turno_dealer(total_jugador:int):
    carta1 = sacar_carta_dealer(0)
    carta2 = sacar_carta_dealer(carta1)
    total_dealer = carta1 + carta2
    print("\nEl dealer tiene un" , carta1 ,"y un" , carta2)

    while total_dealer < total_jugador:
        nueva_carta = sacar_carta_dealer(total_dealer)
        total_dealer += nueva_carta 
    print("El dealer revela su total:", total_dealer)
    return total_dealer

# Juego de blackjack con saldo
def blackjack(saldo):
    print("\n----- Bienvenido al Blackjack -----")
    apuesta_minima = 10
    while saldo >= apuesta_minima:
        print("\nTu saldo actual es:", saldo)
        apuesta = int(input("\n¿Cuánto quieres apostar?: "))

        # Validar apuesta
        if apuesta < apuesta_minima or apuesta > saldo:
            print("Apuesta inválida. El minimo monto de apuesta es de" , apuesta_minima)
            continue

        jugador = turno_jugador()

        if jugador > 21:
            print("\nTe pasaste de 21. Pierdes ")
            saldo = saldo - apuesta
        else:
            dealer = turno_dealer(jugador)

            if dealer > 21:
                print("\nEl dealer se pasó de 21. ¡Ganaste!")
                saldo = saldo + apuesta
            elif jugador > dealer:
                print("\nTu total:", jugador, " | Dealer:", dealer)
                print("¡Ganaste! ")
                saldo = saldo + apuesta
            elif jugador < dealer:
                print("\nTu total:", jugador, " | Dealer:", dealer)
                print("Perdiste")
                saldo = saldo - apuesta
            else:
                print("\nEmpate (la apuesta se devuelve)")

        print("Saldo actual:", saldo)

        if saldo < apuesta_minima:
            print("\nTe quedaste sin dinero para seguir jugando blackjack ")
            break

        seguir = input("\n¿Quieres jugar otra ronda de Blackjack? (Ingrese 1 para seguir jugando o cualquier otra tecla para salir): ")
        if seguir != "1":
            print("Saliste del blackjack con un saldo de:", saldo)
            break
    
    return saldo

# blackjack(50)