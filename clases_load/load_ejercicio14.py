from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio14 import VerificadorPrimos

class Ejercicio14(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio14.ui', self)
        
        self.calcular.clicked.connect(self.calcular_VerificadorPrimos)

    def calcular_VerificadorPrimos(self):
        figura = VerificadorPrimos(0) 
        figura.numero = int(self.txt_numero.text())
        resultado = figura.VerificarPrimo()
        if resultado:
            self.lbl_resultado.setText(f'El número {figura.numero} es primo.')
        else:
            self.lbl_resultado.setText(f'El número {figura.numero} no es primo.')
