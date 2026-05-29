from clases.ciclos.ejercicio5 import sumatoria
from clases.ciclos.ejercicio6 import sumatoria
from clases.ciclos.ejercicio7 import Tabla
from clases.ciclos.ejercicio8 import Tabla
from clases.ciclos.ejercicio9 import Palabra
from clases.ciclos.ejercicio10 import Años
from clases.ciclos.ejercicio11 import funciones
from clases.ciclos.ejercicio12 import funciones
from clases.ciclos.ejercicio13 import funciones




class Ciclos(object):
    def __init__(self):
        self.opcion=0
        
    def mostrar_menu_basicos(self):
        print('---MENU CICLOS---')
        print('1- actividad5')
        print('2-actividad6')
        print('3-actividad7')
        print('4-actividad8')     
        print('4-actividad9')
        print('4-actividad10')  
        print('4-actividad11')
        print('4-actividad12')
        print('4-actividad13')





  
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
                figura = Tabla(0)
                figura.leer_datos()
            case 4:
                figura = Tabla()
                figura.tabla()
            case 5:
                #bloque principal
                figura = Palabra()
                figura.leer_datos()
                figura.imprimir()
            case 6:
                #bloque principal
                figura = Años()
                figura.leer_datos()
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
            
    
            
        
                
        
    