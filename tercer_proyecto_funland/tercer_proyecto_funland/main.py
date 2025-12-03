# -*- coding: utf-8 -*-
"""
Created on Thu Nov 13 00:00:30 2025

@author: juany
"""



# Importación de los módulos creados durante el corte
import confiteria as cf
import visitantes as vs
import adivinanza as ad
import teatro as tt


# --------------------------------------
# Menú principal del parque
# --------------------------------------
def menu_principal():
    while True:
        print("\n=======================================")
        print("        BIENVENIDOS A FUNLAND")
        print("=======================================")
        print("1. Confitería")
        print("2. Registro de visitantes")
        print("3. Concurso de adivinanzas")
        print("4. Teatro FunLand")
        print("5. Salir del parque")
        print("=======================================")

        try:
            opcion = int(input("Seleccione una opción: "))
        except ValueError:
            print("Debe ingresar un número válido.")
            continue

        if opcion == 1:
            print("\nAccediendo al módulo de Confitería...")
            # TODO: llamar la función del menú de confitería
            # Ejemplo: Confiteria.menu_confiteria(Confiteria.pedir_saldo())
            cf.main()

        elif opcion == 2:
            print("\nAccediendo al registro de visitantes...")
            # TODO: llamar la función principal del módulo de visitantes
            vs.menu_visitantes()

        elif opcion == 3:
            print("\nAccediendo al concurso de adivinanzas...")
            # TODO: llamar la función principal del módulo de concurso
            ad.jugar_adivinanza()
        elif opcion == 4:
            print("\nAccediendo al teatro FunLand...")
            # TODO: llamar la función principal del módulo de teatro
            tt.menu_teatro()

        elif opcion == 5:
            print("\nGracias por visitar FunLand. ¡Vuelva pronto!")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


# --------------------------------------
# Ejecución del programa principal
# --------------------------------------
menu_principal()
