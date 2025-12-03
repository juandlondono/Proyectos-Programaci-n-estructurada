# Matriz inicial (6 filas x 8 columnas)
teatro = [["O" for _ in range(8)] for _ in range(6)]


def contar_libres():
    """Cuenta cuántos asientos están disponibles en el teatro."""
    libres = 0
    for fila in teatro:
        for asiento in fila:
            if asiento == "O":
                libres += 1
    return libres

def mostrar_teatro():

    print("\n--- ESTADO ACTUAL DEL TEATRO ---")
    encabezado = "   "
    for i in range(8):
        encabezado = encabezado + str(i + 1) + " "
    print(encabezado)

    for i in range(6):
        fila_texto = "F" + str(i + 1) + ": "
        for j in range(8):
            fila_texto = fila_texto + teatro[i][j] + " "
        print(fila_texto)



def reservar_asientos():
    disponibles = contar_libres()
    if disponibles == 0:
        print("No hay asientos disponibles. El teatro está lleno.")
        return

    print("Actualmente hay", disponibles, "asientos disponibles.")
    try:
        cantidad = int(input("¿Cuántos asientos desea reservar?: "))
        if cantidad <= 0:
            print("Debe reservar al menos uno.")
            return
        if cantidad > disponibles:
            print("Solo hay", disponibles, "asientos libres. Intente con menos.")
            return
    except ValueError:
        print("Debe ingresar un número válido.")
        return

    reservados = 0
    while reservados < cantidad:
        mostrar_teatro()
        print("Reserva", reservados + 1, "de", cantidad)

        try:
            fila = int(input("Ingrese la fila (1-6): ")) - 1
            col = int(input("Ingrese la columna (1-8): ")) - 1

            if fila < 0 or fila >= 6 or col < 0 or col >= 8:
                print("Posición fuera de rango. Intente nuevamente.")
                continue

            if teatro[fila][col] == "X":
                print("Ese asiento ya está ocupado. Elija otro.")
                continue

            teatro[fila][col] = "X"
            reservados += 1
            print("Asiento reservado exitosamente.\n")

        except ValueError:
            print("Debe ingresar números válidos.")

    print("\nReserva completada. Total de asientos reservados:", reservados)
    print("Asientos restantes:", contar_libres())


def menu_teatro():

    while True:
        print("\n--- MENÚ TEATRO FUNLAND ---")
        print("1. Ver teatro")
        print("2. Reservar asientos")
        print("3. Ver cantidad de asientos libres")
        print("4. Volver al menú principal")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Debe ingresar un número válido.")
            continue

        if opcion == 1:
            mostrar_teatro()
        elif opcion == 2:
            reservar_asientos()
        elif opcion == 3:
            print("\nAsientos libres:", contar_libres())
        elif opcion == 4:
            print("Volviendo al menú principal...")
            break
        else:
            print("Opción no válida.")
