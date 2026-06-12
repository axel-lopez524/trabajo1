from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.basicos.ejercicio1 import Recta

class Ejercicio1(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio1.ui', self)
        
        
        
        self.calcular.clicked.connect(self.calcular_pendiente)

    def calcular_pendiente(self):
        figura = Recta(0, 0, 0, 0)
        figura.x1 = int(self.txt_x1.text())
        figura.x2 = int(self.txt_x2.text())
        figura.y1 = int(self.txt_y1.text())
        figura.y2 = int(self.txt_y2.text())
        pendiente = figura.pendiente()
        self.lbl_resultado.setText(f'm = {pendiente}')
