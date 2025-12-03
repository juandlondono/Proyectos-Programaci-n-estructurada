# -*- coding: utf-8 -*-

import random

# Listas paralelas: categorías y palabras
categorias = ["Atracciones", "Comidas", "Eventos"]

palabras_atracciones = ["rueda", "montaña", "carrusel", "tiovivo"]
palabras_comidas = ["crispetas", "algodon", "nachos", "gaseosa"]
palabras_eventos = ["teatro", "concierto", "desfile", "circo"]


def seleccionar_categoria():
    print("\nCATEGORÍAS DISPONIBLES:")
    for i in range(len(categorias)):
        print(i + 1, ".", categorias[i])

    try:
        opcion = int(input("Seleccione una categoría (1-3): "))
    except ValueError:
        print("Debe ingresar un número válido.")
        opcion = 0

    if opcion == 1:
        return palabras_atracciones
    elif opcion == 2:
        return palabras_comidas
    elif opcion == 3:
        return palabras_eventos
    else:
        print("Opción inválida. Se seleccionará una categoría aleatoria.")
        return random.choice([palabras_atracciones, palabras_comidas, palabras_eventos])


def jugar_adivinanza():
    palabras = seleccionar_categoria()
    palabra = random.choice(palabras)
    progreso = ["_"] * len(palabra)
    letras_usadas = []
    intentos = 6

    print("\nBienvenido")
    print("Adivina la palabra secreta letra por letra.\n")

    while intentos > 0:
        print("\nPalabra:", progreso)  # Muestra la lista directamente
        print("Intentos restantes:", intentos)
        if len(letras_usadas) == 0:
            print("Letras usadas: Ninguna")
        else:
            print("Letras usadas:", letras_usadas)

        letra = input("Ingresa una letra: ").lower().strip()

        # Validaciones básicas
        if len(letra) != 1:
            print("Debes ingresar solo una letra.")
            continue

        if letra < "a" or letra > "z":
            print("Solo se permiten letras del alfabeto.")
            continue

        if letra in letras_usadas:
            print("Ya usaste esa letra, prueba otra.")
            continue

        letras_usadas.append(letra)

        # Recorrido parcial: busca si la letra está en la palabra
        encontrada = False
        for i in palabra:
            if i == letra:
                encontrada = True
                break

        if not encontrada:
            intentos -= 1
            print("La letra", letra, "no está en la palabra.")
            continue

        # Recorrido completo: reemplaza los guiones por la letra encontrada
        for i in range(len(palabra)):
            if palabra[i] == letra:
                progreso[i] = letra

        # Verificar si completó la palabra
        completa = True
        for letra_p in progreso:
            if letra_p == "_":
                completa = False
                break

        if completa:
            print("\n¡Felicidades! Adivinaste la palabra:", palabra.upper())
            break

    else:
        print("\nSe acabaron los intentos. La palabra era:", palabra.upper())

    print("\nGracias por jugar en la Atracción Misteriosa de FunLand")





