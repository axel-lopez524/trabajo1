from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.condicionales.ejercicio17 import Division

class Ejercicio17(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi('ui/ejercicio17.ui', self)
        
        self.calcular.clicked.connect(self.calcular_Division)

    def calcular_Division(self):
        figura = Division(0, 0) 
        figura.dividendo = int(self.txt_dividendo.text())
        figura.divisor = int(self.txt_divisor.text())
        resultado = figura.dividir()
        if resultado is not None:
            self.lbl_resultado.setText(f'El resultado de la división es: {resultado}')
        else:
            self.lbl_resultado.setText('Error: División por cero no permitida.')