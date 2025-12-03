import math

# ==============================
# BIENVENIDA
# ==============================
print("Bienvenido a la constructora")
print('Ingrese sus datos por favor')

# ==============================
# ENTRADA DE DATOS DEL CLIENTE
# ==============================
nombre = input("Inserte su nombre: ")
telefono = input("Inserte su teléfono: ")
genero = input("Inserte H si es hombre, M si es mujer o cualquier otra letra si prefiere no responder: ")
edad = int(input("Inserte su edad: "))

# ==============================
# VALIDACIÓN DE EDAD
# ==============================
if edad < 18:
    print("Debe ser mayor de edad para contactar la constructora.")
else:
    # ==============================
    # MENSAJE DE BIENVENIDA PERSONALIZADO
    # ==============================
    if genero.lower() == "h":
        print("\nBienvenido señor", nombre)
    elif genero.lower() == "m":
        print("\nBienvenida señora", nombre)
    else:
        print("\nBienvenid@ señor@", nombre)

    # ==============================
    # DECLARACIÓN DEL INVENTARIO
    # ==============================
    
    # Ladrillo
    ladrillo_largo = 20
    ladrillo_ancho = 10
    ladrillo_alto = 5
    ladrillo_precio = 1500
    ladrillo_peso = 5
    ladrillo_unidades = 2500

    # Barra de acero
    barra_diametro = 5
    barra_largo = 600
    barra_precio = 50000
    barra_peso = 100
    barra_unidades = 520

    # Cemento
    cemento_largo = 50
    cemento_ancho = 30
    cemento_alto = 15
    cemento_precio = 30000
    cemento_peso = 50
    cemento_unidades = 280

    # Tubo de PVC
    pvc_diametro = 10
    pvc_largo = 400
    pvc_precio = 15000
    pvc_peso = 10
    pvc_unidades = 600



    # Control del pedido
    pedido_posible = True

    # ==============================
    # CÁLCULO DE VOLÚMENES UNITARIOS
    # ==============================
    volumen_ladrillo = (ladrillo_largo * ladrillo_ancho * ladrillo_alto) / 1000000
    volumen_barra = (((barra_diametro / 2) ** 2) * math.pi * barra_largo) / 1000000
    volumen_cemento = (cemento_largo * cemento_ancho * cemento_alto) / 1000000
    volumen_pvc = (((pvc_diametro / 2) ** 2) * math.pi * pvc_largo) / 1000000

    # ==============================
    # MENÚ PRINCIPAL
    # ==============================
    print("\n-------- MENÚ --------\n")
    print("1. Realizar pedido")
    print("2. Mostrar inventario")
    print("3. Conocer la promoción")
    print("4. Mostrar volúmenes de materiales")
    print("Cualquier otra tecla para salir\n")

    opcion = input("Ingrese la opción deseada: ")
    
    
    #match opcion:
    
        # ==============================
        # OPCIÓN 1: REALIZAR PEDIDO
        # ==============================
      #  case "1":

    # ==============================
    # OPCIÓN 1: REALIZAR PEDIDO
    # ==============================
    if opcion == "1":
        presupuesto = float(input("\nInserte el presupuesto disponible: "))
        cant_ladrillos = int(input("Cantidad de ladrillos: "))
        cant_barra = int(input("Cantidad de barras de acero: "))
        cant_cemento = int(input("Cantidad de sacos de cemento: "))
        cant_pvc = int(input("Cantidad de tubos de PVC: "))
        distancia = float(input("Ingrese la distancia a la que se encuentra el lugar de entrega en km: "))
        tiempo_espera = 0
        
            # Camiones
        lim_peso_camion = 10000   # en kg
        lim_volumen_camion = 15   # en m³
        camiones_necesarios = 0
        valor_camion = 100000

        # Volumen y peso por material
        volumen_total_ladrillos = volumen_ladrillo * cant_ladrillos
        peso_total_ladrillos = cant_ladrillos * ladrillo_peso

        volumen_total_barras = volumen_barra * cant_barra
        peso_total_barras = cant_barra * barra_peso

        volumen_total_cemento = volumen_cemento * cant_cemento
        peso_total_cemento = cant_cemento * cemento_peso

        volumen_total_pvc = volumen_pvc * cant_pvc
        peso_total_pvc = cant_pvc * pvc_peso

        # Totales
        volumen_pedido = volumen_total_ladrillos + volumen_total_barras + volumen_total_cemento + volumen_total_pvc
        peso_pedido = peso_total_ladrillos + peso_total_barras + peso_total_cemento + peso_total_pvc
        valor_pedido = (cant_ladrillos * ladrillo_precio) + (cant_barra * barra_precio) + (cant_cemento * cemento_precio) + (cant_pvc * pvc_precio)

        # Verificación de inventario
        if cant_ladrillos <= ladrillo_unidades and cant_barra <= barra_unidades and cant_cemento <= cemento_unidades and cant_pvc <= pvc_unidades:
            # Verificación de presupuesto
            if presupuesto < valor_pedido:
                print("Presupuesto insuficiente. El valor del pedido es:", valor_pedido)
                pedido_posible = False
        else:
            print("La cantidad pedida de algún material supera el inventario disponible.")
            esperar = input("Si desea esperar 24 horas mientras se consiguen el resto de materiales faltantes, ingrese la tecla 1. De resto oprima cualquier otra tecla: ")
            
            if esperar == "1":
                
                tiempo_espera += 24
                print("Se han agregado 24 horas al tiempo de espera.")
            
            else:
                pedido_posible = False
            

        # Cálculo de camiones
        camiones_peso = math.ceil(peso_pedido / lim_peso_camion)
        camiones_volumen = math.ceil(volumen_pedido / lim_volumen_camion)
        
        if camiones_peso > camiones_necesarios:
            camiones_necesarios = camiones_peso
        
        
        if camiones_volumen > camiones_necesarios:
            camiones_necesarios = camiones_volumen
        
        #Clasificacion distancia
            
        if distancia >= 0 and distancia <= 10:
            distancia = "cerca"
            tiempo_espera += 1
            costo_extra = 0
        
        elif distancia > 10 and distancia <= 30:
            distancia = "normal"
            tiempo_espera += 2
            costo_extra = 50000
        
        elif distancia > 30 and distancia <= 60:
            distancia = "lejos"
            tiempo_espera += 5
            costo_extra = 120000
            
        else:
            print("la distancia es mayor a la cobertura disponible.")
            pedido_posible = False
            
        
        
        
        
        #Promocion
        promo = False
        camiones_pagos = camiones_necesarios
        if distancia == "cerca" or distancia == "normal":
            
            if valor_pedido >= 5000000:
                
                
                camiones_pagos = camiones_necesarios - 1
                promo = True
                
                
                
        #precio transporte
                
        costo_transporte = camiones_pagos * valor_camion
        
        #precio total
       
        valor_total = valor_pedido + costo_extra + costo_transporte
        
        
        
        
            
        

        # ==============================
        # SALIDAS
        # ==============================
        if pedido_posible:
            print("\nPedido tomado\n")
            print("Valor de los materiales pedidos:", valor_pedido)
            print("Volumen total:", volumen_pedido, "m³")
            print("Peso total:", peso_pedido, "kg")
            print("\nCamiones necesarios:", camiones_necesarios)
            if promo == True:
                print("Se le ha aplicado la promocion de un viaje de camion gratis por superar la cifra de cinco millones en materiales.")
            print("Camiones a pagar:" , camiones_pagos)
            print("Costo del transporte:", costo_transporte)
            print("\nDistancia:" , distancia)
            print("costo extra por la distancia:" , costo_extra)
            print("\nValor total:", valor_total, "pesos")
            print("Presupuesto restante:", presupuesto - valor_total)
            print("\nTiempo de espera para la entrega:" , tiempo_espera , "horas")
            print('\n')
            print("Inventario actualizado:")
            print("  Ladrillos:", ladrillo_unidades - cant_ladrillos)
            print("  Barras de acero:", barra_unidades - cant_barra)
            print("  Sacos de cemento:", cemento_unidades - cant_cemento)
            print("  Tubos de PVC:", pvc_unidades - cant_pvc)
            
            

            # Mensaje de despedida personalizado
                
            if genero.lower() == 'h':
                print('\nmuchas gracias señor' , nombre , 'por su pedido. Se le informara cuando parta su pedido por medio del siguiente numero:' , telefono)
                
            elif genero.lower() == 'm':
                print('\nmuchas gracias señora' , nombre , 'por su pedido. Se le informara cuando parta su pedido por medio del siguiente numero:' , telefono)
            
            else:
                print('\nmuchas gracias señor@' , nombre , 'por su pedido. Se le informara cuando parta su pedido por medio del siguiente numero:' , telefono)

        else:
            print("El pedido no se pudo realizar. Vuelva a intentarlo.")

    # ==============================
    # OPCIÓN 2: MOSTRAR INVENTARIO
    # ==============================
    elif opcion == "2":
        print("\n--- Inventario disponible ---")
        print("Ladrillos:", ladrillo_unidades, 'Precio:' , ladrillo_precio)
        print("Barras de acero:", barra_unidades, 'Precio:' , barra_precio )
        print("Sacos de cemento:", cemento_unidades, 'Precio:' , cemento_precio)
        print("Tubos de PVC:", pvc_unidades , 'Precio:' , pvc_precio)

    # ==============================
    # OPCIÓN 3: PROMOCIÓN
    # ==============================
    elif opcion == "3":
        print("\n--- Promoción ---")
        print("Si su pedido supera los $5,000,000 y la distancia es 'Cerca' o 'Normal', recibe un viaje de camión gratis para transportar su pedido.")

    # ==============================
    # OPCIÓN 4: VOLÚMENES Y peso
    # ==============================
    elif opcion == "4":
        print("\n--- Volúmenes unitarios ---")
        print("Ladrillo:", volumen_ladrillo, "m³")
        print("Barra de acero:", volumen_barra, "m³")
        print("Saco de cemento:", volumen_cemento, "m³")
        print("Tubo de PVC:", volumen_pvc, "m³")

    # ==============================
    # OPCIÓN 5: SALIR
    # ==============================
    else:
        print("Hasta luego...")
