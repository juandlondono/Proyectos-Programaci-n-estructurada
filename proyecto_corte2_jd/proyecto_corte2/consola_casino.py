# -*- coding: utf-8 -*-
"""
Created on Wed Sep 24 06:28:09 2025

@author: juany
"""

import ppt
import ruleta
import blackjack as bk



def juego1(saldo: int)->int:
    
    vidas_jugador = 3
    vidas_pc = 3
    
    
    jueguito = ppt.piedra_papel_tijera(vidas_jugador, vidas_pc, saldo)
    
 
    
    saldo = jueguito
    # print('su saldo tras la partida es de: ' , saldo)
    return saldo

def juego2(saldo: int)->int:
    
    rule = ruleta.ruleta(saldo)
    
    saldo = rule
    # print('su saldo tras la partida es de: ' , saldo)
    
    
    return saldo

def juego3(saldo:int)->int:
    
    black21 = bk.blackjack(saldo)
    
    saldo = black21
    
    return saldo

def main():
    
    saldo = int(input('Ingrese el saldo con el que va a entrar al casino: '))
    while True:
        
        print('\n-----MENU DEL CASINO-----\n')
        print('1. Piedra, papel o tijera')
        print('2. Ruleta')
        print('3. Blackjack')
        print('4. Ver saldo')
        print('5. Salir')
        
        opcion = input('Ingrese el juego que quiera jugar: ')
        
        if opcion == '1':
            print('\nEntrando al juego de piedra, papel o tijera...')
            
            saldo = juego1(saldo)
            print('Saldo actual:' , saldo)
        
        elif opcion == '2':
            print('\nEntrando a la ruleta...')
            saldo = juego2(saldo)

            print('Saldo actual:' , saldo)
        
        elif opcion == '3':
            print("Entrando al blackjack...")
            saldo = juego3(saldo)
            
        elif opcion == '4':
            print('Su saldo es de:' , saldo)
      
        elif opcion == '5':
            print('Su saldo final es de:' , saldo)
            print('Saliendo del casino...')
            break
        
        else:
            print('Dato no valido')
            continue
        
        if saldo < 10:
            print('su saldo es insuficiente para jugar algun juego')
            break
        
        
    return None

main()