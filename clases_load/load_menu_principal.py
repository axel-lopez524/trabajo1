from PyQt5.QtWidgets import QMainWindow
from PyQt5 import uic 

from clases_load.load_ejercicio1 import Ejercicio1
from clases_load.load_ejercicio2 import Ejercicio2
from clases_load.load_ejercicio3 import Ejercicio3
from clases_load.load_ejercicio4 import Ejercicio4
from clases_load.load_ejercicio5 import Ejercicio5
from clases_load.load_ejercicio6 import Ejercicio6
from clases_load.load_ejercicio7 import Ejercicio7
from clases_load.load_ejercicio8 import Ejercicio8
from clases_load.load_ejercicio9 import Ejercicio9
from clases_load.load_ejercicio10 import Ejercicio10
from clases_load.load_ejercicio11 import Ejercicio11
from clases_load.load_ejercicio12 import Ejercicio12
from clases_load.load_ejercicio13 import Ejercicio13
from clases_load.load_ejercicio14 import Ejercicio14
from clases_load.load_ejercicio15 import Ejercicio15
from clases_load.load_ejercicio16 import Ejercicio16
from clases_load.load_ejercicio17 import Ejercicio17
from clases_load.load_ejercicio18 import Ejercicio18
from clases_load.load_ejercicio19 import Ejercicio19
from clases_load.load_ejercicio20 import Ejercicio20
from clases_load.load_ejercicio21 import Ejercicio21
from clases_load.load_ejercicio22 import Ejercicio22    
from clases_load.load_ejercicio23 import Ejercicio23
from clases_load.load_ejercicio25 import Ejercicio25







class MenuPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("ui/menu_principal.ui", self)
        self.actionejercicio1.triggered.connect(self.abrir_ejercicio1)
        self.actionejercicio2.triggered.connect(self.abrir_ejercicio2)
        self.actionejercicio3.triggered.connect(self.abrir_ejercicio3)
        self.actionejercicio4.triggered.connect(self.abrir_ejercicio4)
        self.actionejercicio5.triggered.connect(self.abrir_ejercicio5)
        self.actionejercicio6.triggered.connect(self.abrir_ejercicio6)
        self.actionejercicio7.triggered.connect(self.abrir_ejercicio7)
        self.actionejercicio8.triggered.connect(self.abrir_ejercicio8)
        self.actionejercicio9.triggered.connect(self.abrir_ejercicio9)
        self.actionejercicio10.triggered.connect(self.abrir_ejercicio10)
        self.actionejercicio11.triggered.connect(self.abrir_ejercicio11)
        self.actionejercicio12.triggered.connect(self.abrir_ejercicio12)
        self.actionejercicio13.triggered.connect(self.abrir_ejercicio13)
        self.actionejercicio14.triggered.connect(self.abrir_ejercicio14)
        self.actionejercicio15_2.triggered.connect(self.abrir_ejercicio15_2)
        self.actionejercicio16_2.triggered.connect(self.abrir_ejercicio16)
        self.actionejercicio17.triggered.connect(self.abrir_ejercicio17)
        self.actionejercicio18.triggered.connect(self.abrir_ejercicio18)
        self.actionejercicio19_2.triggered.connect(self.abrir_ejercicio19_2)
        self.actionejercicio20.triggered.connect(self.abrir_ejercicio20)
        self.actionejercicio21_2.triggered.connect(self.abrir_ejercicio21_2)
        self.actionejercicio22_2.triggered.connect(self.abrir_ejercicio22_2)
        self.actionejercicio23_2.triggered.connect(self.abrir_ejercicio23_2)
        self.actionejercicio25_2.triggered.connect(self.abrir_ejercicio25_2)
            
    def abrir_ejercicio1(self):
        dialogo = Ejercicio1()
        dialogo.exec_()
        
    def abrir_ejercicio2(self):
        dialogo = Ejercicio2()
        dialogo.exec_()

    def abrir_ejercicio3(self):
        dialogo = Ejercicio3()
        dialogo.exec_()
        
    def abrir_ejercicio4(self):
        dialogo = Ejercicio4()
        dialogo.exec_()
        
    def abrir_ejercicio5(self):
        dialogo = Ejercicio5()
        dialogo.exec_()
        
    def abrir_ejercicio6(self):
        dialogo = Ejercicio6()
        dialogo.exec_() 
        
    def abrir_ejercicio7(self):
        dialogo = Ejercicio7()
        dialogo.exec_()
        
    def abrir_ejercicio8(self):
        dialogo = Ejercicio8()
        dialogo.exec_()
        
    def abrir_ejercicio9(self):
        dialogo = Ejercicio9()
        dialogo.exec_()
        
    def abrir_ejercicio10(self):
        dialogo = Ejercicio10()
        dialogo.exec_()
        
    def abrir_ejercicio11(self):
        dialogo = Ejercicio11()
        dialogo.exec_()

    def abrir_ejercicio12(self):
        dialogo = Ejercicio12()
        dialogo.exec_()

    def abrir_ejercicio13(self):
        dialogo = Ejercicio13()
        dialogo.exec_()
        
    def abrir_ejercicio14(self):
        dialogo = Ejercicio14()
        dialogo.exec_()
        
    def abrir_ejercicio15_2(self):
        dialogo = Ejercicio15()
        dialogo.exec_()
        
    def abrir_ejercicio16(self):
        dialogo = Ejercicio16()
        dialogo.exec_()
        
    def abrir_ejercicio17(self):
        dialogo = Ejercicio17()
        dialogo.exec_()
        
    def abrir_ejercicio18(self):
        dialogo = Ejercicio18()
        dialogo.exec_()
        
    def abrir_ejercicio19_2(self):
        dialogo = Ejercicio19()
        dialogo.exec_()
        
    def abrir_ejercicio20(self):
        dialogo = Ejercicio20()
        dialogo.exec_()
        
    def abrir_ejercicio21_2(self):
        dialogo = Ejercicio21()
        dialogo.exec_()
        
    def abrir_ejercicio22_2(self):
        dialogo = Ejercicio22()
        dialogo.exec_()
        
    def abrir_ejercicio23_2(self):
        dialogo = Ejercicio23()
        dialogo.exec_()
        
    
        
    def abrir_ejercicio25_2(self):
        dialogo = Ejercicio25()
        dialogo.exec_()

    #def abrir_ejercicio3(self):
    #    pass

    #def abrir_ejercicio4(self):
    #    pass