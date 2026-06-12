from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.basicos.ejercicio3 import Funciones

class Ejercicio3(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio3.ui', self)
        
        
        
        self.calcular.clicked.connect(self.calcular_pendiente)

    def calcular_pendiente(self):
        figura = Funciones(0, 0, 0) 
        figura.x = int(self.txt_x.text())
        figura.mu = int(self.txt_mu.text()) 
        figura.sigma = int(self.txt_sigma.text())
        fx = figura.funciones()
        self.lbl_resultado.setText(f'fx = {fx}')
       
        
