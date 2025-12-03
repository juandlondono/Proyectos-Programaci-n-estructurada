

import random



def piedra_papel_tijera(vidas_jugador: int, vidas_pc: int, saldo: int)-> int:
    
    print('\n----------')
    print('\n----------')
    
    print('Bienvenido al piedra, papel o tijera')
    entrada = 10
    if saldo >= entrada:
        print('se le han descontado 10 fichas para jugar el juego.')
        saldo -= entrada
        while vidas_jugador > 0 and vidas_pc > 0:
    
            #opcion jugador
            print('\nPreparado para escoger que sacaras?\n1. Piedra\n2. Papel\n3.Tijera\n')
            opcion_jugador = input('ingrese el numero correspondiente a la opcion que desea elegir: ')
            
            if opcion_jugador == "1": 
                opcion_jugador = 'piedra'
                
            elif opcion_jugador == '2':
                opcion_jugador = 'papel'
                
            elif opcion_jugador == '3':
                opcion_jugador = 'tijera'
            
            else:
                print('opcion no valida')
                opcion_jugador = 0
                
            
            #opcion pc
            
            opcion_pc = random.randint(1, 3)
            # print(opcion_pc)
            
            if opcion_pc == 1: 
                opcion_pc = 'piedra'
                
            elif opcion_pc == 2:
                opcion_pc = 'papel'
                
            elif opcion_pc == 3:
                opcion_pc = 'tijera'
                
            print('\nEl pc ha escogido: ' , opcion_pc)   
            print('Has escogido: ' , opcion_jugador, '\n')
            
            if opcion_jugador == 'piedra' and opcion_pc == 'tijera':           
                print('Has ganado')
                vidas_pc -= 1
            
            elif opcion_jugador == 'piedra' and opcion_pc == 'papel':  
                print('Has perdido una vida')
                vidas_jugador -= 1
            
            elif opcion_jugador == 'piedra' and opcion_pc == 'piedra': 
                print('empate')
                
            elif opcion_jugador == 'papel' and opcion_pc == 'piedra':  
                print('Has ganado')
                vidas_pc -= 1
            
            elif opcion_jugador == 'papel' and opcion_pc == 'tijera':     
                print('Has perdido una vida')
                vidas_jugador -= 1
            
            elif opcion_jugador == 'papel' and opcion_pc == 'papel':  
                print('empate')
            
            elif opcion_jugador == 'tijera' and opcion_pc == 'papel':  
                print('Has ganado')
                vidas_pc -= 1
            
            elif opcion_jugador == 'tijera' and opcion_pc == 'piedra': 
                print('Has perdido una vida')
                vidas_jugador -= 1
            
            
            elif opcion_jugador == 'tijera' and opcion_pc == 'tijera': 
                print('empate')
            
            else:
                print('se ingreso mal un dato. vuelva a repetir')
                
            
            print('\nvidas restantes del jugador:' , vidas_jugador)
            print('vidas restantes pc:' , vidas_pc , '\n')
            print('----------')
            
            
        if vidas_jugador > vidas_pc:
            print('Has derrotado al pc')        
            saldo += (entrada*2)
        
        elif vidas_pc > vidas_jugador:
            print('Has sido derrotado')
            
        
        print('Nuevo saldo:' , saldo )
        return saldo

    else:
        print('no tienes fichas suficientes para jugar')
        
    return saldo
        


        
        