import random



# Precios
precio_crispetas = 10
precio_gaseosa = 7.5
precio_algodon = 5
precio_nachos = 8
precio_chocolatina = 3.5

# Stock
stock_crispetas = 40
stock_gaseosa = 35
stock_algodon = 30
stock_nachos = 25
stock_chocolatina = 50




def ruleta_promocional(total):
    """Activa una ruleta para compras mayores o iguales a 20$."""
    print("\nHas activado la ruleta promocional.")
    try:
        premio = random.randint(1, 5)
        if premio == 1:
            print("Ganaste 10% de descuento.")
            total *= 0.9
        elif premio == 2:
            print("Ganaste 25% de descuento.")
            total *= 0.75
        elif premio == 3:
            print("Tu compra es completamente gratis.")
            total = 0
        elif premio == 4:
            print("No ganaste premio esta vez.")
        else:
            print("Ganaste un cupón para la próxima visita (sin efecto ahora).")
    except Exception as e:
        print(f"Ocurrió un error en la ruleta: {e}")
    return total




def comprar_producto(saldo):
    """Permite al usuario comprar productos y retorna el saldo actualizado."""
    global stock_crispetas, stock_gaseosa, stock_algodon, stock_nachos, stock_chocolatina

    while True:
        print("\n--- MENÚ DE PRODUCTOS ---")
        print("1. Crispetas - $10 (Stock:", stock_crispetas, ")")
        print("2. Gaseosa - $7.5 (Stock:", stock_gaseosa, ")")
        print("3. Algodón de azúcar - $5 (Stock:", stock_algodon, ")")
        print("4. Nachos - $8 (Stock:", stock_nachos, ")")
        print("5. Chocolatina - $3.5 (Stock:", stock_chocolatina, ")")
        print("6. Volver al menú principal")

        try:
            opcion = int(input("Seleccione un producto (1-6): "))
            if opcion == 6:
                print("Volviendo al menú principal...")
                break

            if opcion not in range(1, 6):
                raise ValueError("Debe seleccionar una opción válida (1-6).")

            cantidad = int(input("Ingrese la cantidad deseada: "))
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser mayor que 0.")

        except ValueError as e:
            print(f"Error: {e}")
            continue

        # Determinar producto seleccionado y verificar stock
        if opcion == 1:
            nombre, precio, stock_actual = "Crispetas", precio_crispetas, stock_crispetas
        elif opcion == 2:
            nombre, precio, stock_actual = "Gaseosa", precio_gaseosa, stock_gaseosa
        elif opcion == 3:
            nombre, precio, stock_actual = "Algodón de azúcar", precio_algodon, stock_algodon
        elif opcion == 4:
            nombre, precio, stock_actual = "Nachos", precio_nachos, stock_nachos
        elif opcion == 5:
            nombre, precio, stock_actual = "Chocolatina", precio_chocolatina, stock_chocolatina

        if cantidad > stock_actual:
            print(f"No hay suficiente stock de {nombre}. Solo quedan {stock_actual} unidades.")
            continue

        total = cantidad * precio
        print(f"Total a pagar por {cantidad} {nombre}: ${total:.2f}")

        if total > saldo:
            print("Saldo insuficiente para realizar esta compra.")
            continue

        # Aplicar ruleta si aplica
        if total >= 20:
            total = ruleta_promocional(total)

        # Actualizar saldo y stock
        saldo -= total
        if opcion == 1:
            stock_crispetas -= cantidad
        elif opcion == 2:
            stock_gaseosa -= cantidad
        elif opcion == 3:
            stock_algodon -= cantidad
        elif opcion == 4:
            stock_nachos -= cantidad
        elif opcion == 5:
            stock_chocolatina -= cantidad

        print(f"Compra exitosa. Nuevo saldo: ${saldo:.2f}")

    return saldo




def menu_confiteria(saldo):
    """Muestra el menú principal de la confitería."""
    while True:
        print("\n--- BIENVENIDO A FUNLAND CONFITERÍA ---")
        print("1. Comprar producto")
        print("2. Ver información de la confitería")
        print("3. Salir")

        try:
            opcion = int(input("Seleccione una opción (1-3): "))

            if opcion == 1:
                saldo = comprar_producto(saldo)
            elif opcion == 2:
                print("\nConfitería FunLand – Información general:")
                print("- Productos disponibles: Crispetas, Gaseosa, Algodón de azúcar, Nachos y Chocolatina.")
                print("- Promoción: compras de $20 o más activan la ruleta de premios.")
                print("- Horario de atención: todos los días de 14:00 a 22:00.")
            elif opcion == 3:
                print("Gracias por visitar la confitería FunLand. Hasta pronto.")
                break
            else:
                print("Por favor, seleccione una opción válida (1-3).")

        except ValueError:
            print("Error: Debe ingresar un número válido.")
        except Exception as e:
            print(f"Error inesperado: {e}")
    return



def main():
    try:
        saldo = float(input("Ingrese su saldo disponible: $ "))
        if saldo <= 0:
            raise ValueError("El saldo debe ser mayor que 0.")
    except ValueError as e:
        print(f"Error: {e}")
        saldo = 0

    if saldo > 0:
        menu_confiteria(saldo)
    else:
        print("No se puede iniciar el sistema sin saldo válido.")



