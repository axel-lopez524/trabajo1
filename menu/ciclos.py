from clases.ciclos.ejercicio5 import sumatoria
from clases.ciclos.ejercicio6 import Puntos
from clases.ciclos.ejercicio7 import funciones
from clases.ciclos.ejercicio8 import funciones
from clases.ciclos.ejercicio9 import funciones
from clases.ciclos.ejercicio10 import funciones
from clases.ciclos.ejercicio11 import funciones
from clases.ciclos.ejercicio12 import funciones
from clases.ciclos.ejercicio13 import funciones




class Ciclos(object):
    def __init__(self):
        self.opcion=0
        
    def mostrar_menu_basicos(self):
        print('---MENU CICLOS---')
        print('1- sumatoria')
        print('2-distancia entre dos puntos')
        print('3-calcular funcion')
        print('4-volver al menu principal')
  
    def leer_ejecutar_opcion(self):
        self.opcion=int(input('seleccione la opcion:'))
        match self.opcion:
            case 1:
                figura =sumatoria(0,0,0,0)
                figura.leer_datos()
                figura.pendiente()
                figura.imprimir()
            case 2:
                #bloque principal
                figura = sumatoria(0)
                figura.leer_datos()
                figura.imprimir()
                                
                
            case 3:
                #bloque principal
                figura = funciones(0,0,0)
                figura.leer_datos()
                figura.imprimir()
            case 4:
                pass
            case 5:
                #bloque principal
                figura = funciones(0,0,0)
                figura.leer_datos()
                figura.imprimir()
            case 6:
                pass
            case 7:
                pass
            case 8:
                pass
            case 9:
                pass
                
                
    def ejecutar(self):
        while self.opcion !=10:
            self.mostrar_menu_basicos()
            self.leer_ejecutar_opcion()
            
    
            
        
                
        
    