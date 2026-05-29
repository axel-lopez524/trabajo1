from menu.basicos import Basicos
from menu.condicionales import Condicionales
from menu.ciclos import Ciclos


class Principal(object):
    def __init__(self):
        self.opcion=0
        
    def mostrar_menu_principal(self):
        print('---MENU BASICOS---')

        print('1-basicos')
        print('2-condicionales')
        print('3-ciclos')
        print('4-salir')
       


        
    def leer_ejecutar_opcion(self):
        self.opcion=int(input('selecciona una obcion:'))
        
        match self.opcion:
            case 1:
                basicos=Basicos()
                basicos.ejecutar()
                
            case 2:
                condiciomnales=Condicionales()
                condiciomnales.ejecutar()
                
            case 3:
                ciclos=Ciclos() 
                ciclos.ejecutar()
                
            case 4:
                
                
    def ejecutar(self):
        while self.opcion != 4:
            self.mostrar_menu_principal()
            self.leer_ejecutar_opcion()
                
                
        
    
        