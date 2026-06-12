from PyQt5.QtWidgets import QDialog
from PyQt5 import uic
from clases.ciclos.ejercicio12 import CuentaAtras

class Ejercicio12(QDialog):
    def _init_(self):
        super()._init_()
        uic.loadUi("ui/ejercicio12.ui", self)

        self.btn_calcular.clicked.connect(self.contarAtras)

    def contarAtras(self):
        numero_usuario = int(self.txt_numero.text())

        cuenta_atras = CuentaAtras(numero_usuario)
        
        resultado_texto = cuenta_atras.generar_cuenta()

        self.lbl_resultado.setText(f"Cuenta atrás: {resultado_texto}")