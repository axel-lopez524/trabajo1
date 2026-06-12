from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio25 import InversorFrases

class Ejercicio25(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio25.ui', self)
        
        self.calcular.clicked.connect(self.calcular_InversorFrases)

    def calcular_InversorFrases(self):
        figura = InversorFrases("") 
        figura.frase = self.txt_frase.text()
        resultado = figura.invertir_frase()
        self.lbl_resultado.setText(f'La frase invertida es: {resultado}')
