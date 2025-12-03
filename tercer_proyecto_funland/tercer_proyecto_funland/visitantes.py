
# Listas paralelas
nombres = []
edades = []
atracciones = []


def registrar_visitante():
    """Registra un nuevo visitante en el sistema."""
    try:
        nombre = input("Ingrese el nombre del visitante: ").strip()
        if nombre == "":
            print("El nombre no puede estar vacío.")
            return

        if nombre in nombres:
            print("Ese visitante ya está registrado.")
            return

        edad = int(input("Ingrese la edad del visitante: "))
        if edad <= 0:
            print("La edad debe ser mayor que 0.")
            return

        # Se agregan los datos a las listas
        nombres.append(nombre)
        edades.append(edad)
        atracciones.append(0)

        print(f"Visitante '{nombre}' registrado exitosamente.")

    except ValueError:
        print("Error: la edad debe ser un número entero.")


def registrar_visita():
    """Suma atracciones visitadas a un visitante ya registrado."""
    if len(nombres) == 0:
        print("No hay visitantes registrados.")
        return

    nombre = input("Ingrese el nombre del visitante: ").strip()
    if nombre not in nombres:
        print("El visitante no está registrado.")
        return

    try:
        cantidad = int(input("¿Cuántas atracciones visitó?: "))
        if cantidad <= 0:
            print("La cantidad debe ser positiva.")
            return
    except ValueError:
        print("Error: debe ingresar un número entero.")
        return

    i = nombres.index(nombre)
    atracciones[i] += cantidad
    print(f"Actualización exitosa. {nombre} ha visitado {atracciones[i]} atracciones en total.")


def consultar_visitante():
    """Muestra la información de un visitante sin recorrer listas."""
    if len(nombres) == 0:
        print("No hay visitantes registrados.")
        return

    nombre = input("Ingrese el nombre del visitante: ").strip()

    if nombre in nombres:
        i = nombres.index(nombre)
        print(f"Nombre: {nombres[i]} | Edad: {edades[i]} | Atracciones visitadas: {atracciones[i]}")
    else:
        print("El visitante no está registrado.")


def estadisticas_funland():
    """Muestra estadísticas generales usando funciones integradas."""
    if len(nombres) == 0:
        print("No hay visitantes registrados.")
        return

    try:
        max_atracciones = max(atracciones)
        pos_max = atracciones.index(max_atracciones)
        promedio = sum(atracciones) / len(atracciones)
        total = len(nombres)

        print("\n--- ESTADÍSTICAS FUNLAND ---")
        print(f"Visitante más activo: {nombres[pos_max]} ({max_atracciones} atracciones)")
        print(f"Promedio de atracciones por visitante: {promedio:.2f}")
        print(f"Total de visitantes registrados: {total}")

    except ZeroDivisionError:
        print("Error: no hay datos para calcular estadísticas.")


def menu_visitantes():
    """Muestra el menú principal del módulo de visitantes."""
    while True:
        print("\n--- MENÚ VISITANTES FUNLAND ---")
        print("1. Registrar visitante")
        print("2. Registrar visita")
        print("3. Consultar visitante")
        print("4. Ver estadísticas")
        print("5. Volver al menú principal")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Debe ingresar un número válido.")
            continue

        if opcion == 1:
            registrar_visitante()
        elif opcion == 2:
            registrar_visita()
        elif opcion == 3:
            consultar_visitante()
        elif opcion == 4:
            estadisticas_funland()
        elif opcion == 5:
            print("Volviendo al menú principal de FunLand...")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

