import os
import sys
from PyQt5 import QtWidgets, uic

class ContadorPalabras(QtWidgets.QMainWindow):
    
    def __init__(self):
        super().__init__()
        
        # Obtiene la ruta exacta de la carpeta donde está este archivo .py
        ruta_carpeta = os.path.dirname(os.path.abspath(__file__))
        ruta_ui = os.path.join(ruta_carpeta, "ContadorPalabras.ui")
        
        # Carga la vista usando la ruta segura
        uic.loadUi(ruta_ui, self)
        self.btnContar.clicked.connect(self.ContarPalabras)
        
    def ContarPalabras(self):
        # Recuperar el texto
        texto = self.edtCaracteres.text()
        
        # Separar las palabras
        textoSeparado = texto.split()
        print(textoSeparado)
        
        # Contar las palabras
        cantidadPalabras = len(textoSeparado)
        print("Palabras:", cantidadPalabras)
        self.tvPalabras.setText(f"Palabras: {cantidadPalabras}")
        
        # Contar los caracteres
        totalCaracteres = 0
        for palabra in textoSeparado:
            totalCaracteres += len(palabra)
        totalCaracteres
        self.tvCaracteres.setText(f"Caracteres: {totalCaracteres}")
        
        #aqui abajo logica 
        if cantidadPalabras >= 20:
            self.tvPalabras.setStyleSheet("color: #ff756b")
        else:
            self.tvPalabras.setStyleSheet("color: #000000")
        
        
        if totalCaracteres >= 120:
            self.tvCaracteres.setStyleSheet("color: #ff756b")
        else:
            self.tvCaracteres.setStyleSheet("color: #000000")

        
if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    ventana = ContadorPalabras()
    ventana.show()
    sys.exit(app.exec_())