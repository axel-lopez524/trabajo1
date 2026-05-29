from clases.basicos.ejercicio1 import Recta
from clases.basicos.ejercicio2 import Puntos
from clases.basicos.ejercicio3 import funciones


class Basicos(object):
    def __init__(self):
        self.opcion=0
        
    def mostrar_menu_basicos(self):
        print('---MENU BASICOS---')
        print('1-pendiente de una recta ')
        print('2-distancia entre dos puntos')
        print('3-calcular funcion')
        print('4-volver al menu principal')
  
    def leer_ejecutar_opcion(self):
        self.opcion=int(input('seleccione la opcion:'))
        match self.opcion:
            case 1:
                figura =Recta(0,0,0,0)
                figura.leer_datos()
                figura.pendiente()
                figura.imprimir()
            case 2:
                figura=Puntos(0,0,0,0)
                figura.leer_datos()
                figura.imprimir()
                
                
            case 3:
                #bloque principal
                figura = funciones(0,0,0)
                figura.leer_datos()
                figura.imprimir()
            case 4:
                pass
    def ejecutar(self):
        while self.opcion !=4:
            self.mostrar_menu_basicos()
            self.leer_ejecutar_opcion()
            
    
            
        
                
        
    