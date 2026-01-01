import PyQt5.QtWidgets as qtw
import PyQt5.QtGui as qtg


class MainWindow(qtw.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GAME 1")
        self.setLayout(qtw.QVBoxLayout())

        label = qtw.QLabel("Pick a number")
        label.setFont(qtg.QFont("Helvetica", 18))
        self.layout().addWidget(label)

        number = qtw.QLineEdit()
        number.setObjectName("number")
        number.setText("0")
        self.layout().addWidget(number)

        button = qtw.QPushButton("Submit", clicked = lambda: check_number())
        self.layout().addWidget(button)

        def check_number():
            num = int(number.text())
            if num == 0:
                label.setText("You picked 0")
            elif num % 2 == 0:
                label.setText("You picked an even number")
            else:
                label.setText("You picked an odd number")
            number.setText("0")

        self.show()

app = qtw.QApplication([])
mw = MainWindow()
app.exec_()