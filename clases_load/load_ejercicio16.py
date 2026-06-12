from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio16 import Cant_letra

class Ejercicio16(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio16.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Cant_letras)

    def calcular_Cant_letra(self):
        figura = Cant_letra('', '') 
        figura.palabra = self.txt_palabra.text()
        figura.letra = self.txt_letra.text()
        figura.contar_letra()
        self.lbl_resultado.setText(f'La letra {figura.letra} aparece {figura.contador} veces en la palabra {figura.palabra}')