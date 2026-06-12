from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio8 import Tabla

class Ejercicio8(QDialog):  
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio8.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Tabla)

    def calcular_Tabla(self):
        figura = Tabla(0) 
        figura.n = int(self.txt_n.text())
        resultado = figura.Tabla()
        self.lbl_resultado.setText(f'Tabla = {resultado}')  
        
