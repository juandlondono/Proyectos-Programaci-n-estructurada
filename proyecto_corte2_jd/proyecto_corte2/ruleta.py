# ruleta casino
import random


# saldo: int , apuesta: int
def ruleta(saldo: int)->int:
    print('\n----------')
    print('\n----------')
    print('Bienvenido a la ruleta')
    
    apuesta_minima = 20
    
    while saldo >= apuesta_minima:
        print('\n-----MENU-----')
        print('¿Preparado para jugar?\n')
        print('1. Par o impar.\n2. Rojo o negro.\n3. Por docena.\n4. Numero exacto.\n5. Saltarse esta ronda. \n6. salir.\n')
        opcion = input('Ingrese la opcion por la que va a apostar o si desea salir: ')
        print('\n')
        
        # Validar que la opción sea un número del 1 al 6
        if not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 6:
            print("Opción inválida, inténtelo de nuevo.")
            continue
        
        # resultado ruleta
        numero = random.randint(0, 36)
              
        #par o impar
        if numero == 0:
            par = 'cero'
        elif (numero % 2) == 0 and numero != 0:
            par = 'par'
        elif (numero % 2) != 0:
            par = 'impar'
                
        #color
        if numero == 0:
            color = 'verde'
        elif (numero >= 1 and numero <= 10) or (numero >= 19 and numero <= 28):
            if par == 'par':
                color = 'negro'
            elif par == 'impar':
                color = 'rojo'
        elif (numero >= 11 and numero <= 18) or (numero >= 29 and numero <= 36):
            if par == 'par':
                color = 'rojo'
            elif par == 'impar':
                color = 'negro'
            
        # determinar docena
        if numero == 0:
            docena = 'ninguna docena. Es el cero'
        elif 1 <= numero <= 12:
            docena = 'primera docena (1-12)'
        elif 13 <= numero <= 24:
            docena = 'segunda docena (13-24)'
        elif 25 <= numero <= 36:
            docena = 'tercera docena (25-36)'

                
        #opciones
        if opcion == '6':
            print('hasta luego...')
            break
            
        if opcion == '5':
            print('No se realizaron apuestas en esta ronda.')
            print('\nEl numero es: ' + str(numero) + ', El color es: ' + color + ', Es:' + par + ', cayo en ' + docena)
            continue
            
        apuesta = int(input('Ingrese la cantidad de fichas que va a apostar. Recuerde que la apuesta minima es de 20 fichas: '))
        if apuesta < apuesta_minima or apuesta > saldo:
            print("Apuesta inválida.")
            continue
                
        #resolver apuestas
        saldo -= apuesta
        print('\nse le ha descontado la apuesta a su saldo. Saldo restante:' , saldo, '\n')
                
        if opcion == '1':
            eleccion = input('ingrese 1 para apostar por PAR o ingrese 2 para apostar por IMPAR: ')
            if eleccion == '1' and par == 'par':
                print('Felicidades ha ganado')
                saldo = saldo + (apuesta * 2)
            elif eleccion == '2' and par == 'impar':
                print('Felicidades ha ganado')
                saldo = saldo + (apuesta * 2)
            elif eleccion != '1' and eleccion != '2':
                print('Error al ingresar un dato. Se le devolvera el dinero')
                saldo += apuesta
            else:
                print('Lo lamentamos, ha perdido esta apuesta')
                
        elif opcion == '2':
            eleccion = input('ingrese 1 para apostar por color NEGRO o ingrese 2 para apostar por color ROJO : ')
            if eleccion == '1' and color == 'negro':
                print('Felicidades ha ganado')
                saldo = saldo + (apuesta * 2)
            elif eleccion == '2' and color == 'rojo':
                print('Felicidades ha ganado')
                saldo = saldo + (apuesta * 2)
            elif eleccion != '1' and eleccion != '2':
                print('Error al ingresar un dato. Se le devolvera el dinero')
                saldo += apuesta
            else:
                print('Lo lamentamos, ha perdido esta apuesta')
                        
        elif opcion == '3':
            print("1. Primera docena (1-12)")
            print("2. Segunda docena (13-24)")
            print("3. Tercera docena (25-36)")
            eleccion = input("Elige una docena: ")
            if eleccion == '1' and (1 <= numero <= 12):
                print('Felicidades ha ganado')
                
                saldo = saldo + (apuesta*3)
            elif eleccion == '2' and (13 <= numero <= 24):
                print('Felicidades ha ganado')
                saldo = saldo + (apuesta*3)
                
            elif eleccion == '3' and (25 <= numero <= 36):
                print('Felicidades ha ganado')
                saldo = saldo + (apuesta*3)   
                
            elif eleccion != '1' and eleccion != '2' and eleccion != '3':
                print('Error al ingresar un dato. Se le devolvera el dinero')
                saldo += apuesta
            else:
                print('Lo lamentamos, ha perdido esta apuesta')
                    
        elif opcion == '4':
            eleccion = int(input('Ingrese el numero al que va a apostar: '))
            if eleccion == numero:
                print('INCREIBLE HA ACERTADO EL NUMERO EXACTO')
                saldo = saldo + (apuesta * 36)
            elif eleccion < 0 or eleccion > 36:
                print('Numero no valido. Se le regresara el dinero.')
                saldo += apuesta
            else:
                print('Lo lamentamos, ha perdido esta apuesta.')
                    
        print('\nEl numero es: ' + str(numero) + ', El color es: ' + color + ', Es:' + par + ', cayo en ' + docena)
        print('\nSu nuevo saldo es de:' , saldo)
    
    
    print('\nSu saldo final es de:' , saldo)
        
    return saldo
    
# print(ruleta(50))

