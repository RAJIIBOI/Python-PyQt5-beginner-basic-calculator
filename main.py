from PyQt5.QtWidgets import QLabel, QPushButton, QMainWindow, QApplication, QLineEdit
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
import sys

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle ("Calculator")
        self.setFixedSize(260, 400)

        self.input = QLineEdit(self)
        self.input.resize(250, 50)
        self.input.setFont(QFont("Arial", 20))
        self.input.setAlignment(Qt.AlignRight)

        self.label = QLabel(self)
        self.label.setText("Press the button...")
        self.label.move(10 ,60)
        self.label.setFont(QFont("Arial", 10))

        """1st row"""

        self.btn7 = QPushButton(self)
        self.btn7.pressed.connect(lambda: self.putnum("7"))
        self.btn7.setText("7")
        self.btn7.resize(50, 50)
        self.btn7.move(5, 100)

        self.btn8 = QPushButton(self)
        self.btn8.pressed.connect(lambda: self.putnum("8"))
        self.btn8.setText("8")
        self.btn8.resize(50, 50)
        self.btn8.move(65, 100)
    
        self.btn9 = QPushButton(self)
        self.btn9.pressed.connect(lambda: self.putnum("9"))
        self.btn9.setText("9")
        self.btn9.resize(50, 50)
        self.btn9.move(125, 100)

        self.btnsum = QPushButton(self)
        self.btnsum.pressed.connect(lambda: self.putnum("+"))
        self.btnsum.setText("+")
        self.btnsum.resize(50, 50)
        self.btnsum.move(185, 100)

        """4rth row"""

        self.btn4 = QPushButton(self)
        self.btn4.pressed.connect(lambda: self.putnum("4"))
        self.btn4.setText("4")
        self.btn4.resize(50, 50)
        self.btn4.move(5, 160)

        self.btn5 = QPushButton(self)
        self.btn5.pressed.connect(lambda: self.putnum("5"))
        self.btn5.setText("5")
        self.btn5.resize(50, 50)
        self.btn5.move(65, 160)
    
        self.btn6 = QPushButton(self)
        self.btn6.pressed.connect(lambda: self.putnum("6"))
        self.btn6.setText("6")
        self.btn6.resize(50, 50)
        self.btn6.move(125, 160)

        self.btnsub = QPushButton(self)
        self.btnsub.pressed.connect(lambda: self.putnum("-"))
        self.btnsub.setText("-")
        self.btnsub.resize(50, 50)
        self.btnsub.move(185, 160)

        """3rd row"""

        self.btn3 = QPushButton(self)
        self.btn3.pressed.connect(lambda: self.putnum("3"))
        self.btn3.setText("3")
        self.btn3.resize(50, 50)
        self.btn3.move(5, 220)

        self.btn2 = QPushButton(self)
        self.btn2.pressed.connect(lambda: self.putnum("2"))
        self.btn2.setText("2")
        self.btn2.resize(50, 50)
        self.btn2.move(65, 220)
    
        self.btn1 = QPushButton(self)
        self.btn1.pressed.connect(lambda: self.putnum("1"))
        self.btn1.setText("1")
        self.btn1.resize(50, 50)
        self.btn1.move(125, 220)

        self.btndiv = QPushButton(self)
        self.btndiv.pressed.connect(lambda: self.putnum("/"))
        self.btndiv.setText("/")
        self.btndiv.resize(50, 50)
        self.btndiv.move(185, 220)
        
        """4rth row"""

        self.btn = QPushButton(self)
        self.btn.pressed.connect(self.calculate)
        self.btn.setText("=")
        self.btn.resize(50, 50)
        self.btn.move(5, 280)

        self.btn1 = QPushButton(self)
        self.btn1.pressed.connect(lambda: self.putnum("0"))
        self.btn1.setText("0")
        self.btn1.resize(50, 50)
        self.btn1.move(65, 280)

        self.dotbtn = QPushButton(self)
        self.dotbtn.pressed.connect(lambda: self.putnum("."))
        self.dotbtn.setText(".")
        self.dotbtn.resize(50, 50)
        self.dotbtn.move(125, 280)

        self.btnmul = QPushButton(self)
        self.btnmul.pressed.connect(lambda: self.putnum("*"))
        self.btnmul.setText("+")
        self.btnmul.resize(50, 50)
        self.btnmul.move(185, 280)

    def putnum(self, number):
        current = self.input.text()
        self.input.setText(current + number)

    def calculate(self):
        try:
            expression = self.input.text()
            answer = eval(expression)
            answer = str(answer)
            self.label.setText(answer)
            self.label.setStyleSheet("color: white")

        except ZeroDivisionError:
            self.label.setText("Can't divide with 0!")
            self.label.setStyleSheet("color: red")
        except SyntaxError:
            self.label.setText("Syntax error!")
            self.label.setStyleSheet("color: red")
        except NameError:
            self.label.setText("Name Error!")
            self.label.setStyleSheet("color: red")
        except:
            self.label.setText("Unexpected error!")
            self.label.setStyleSheet("color: red")


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
