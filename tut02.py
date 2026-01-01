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

        menu = qtw.QComboBox(self,
                             editable = True,
                             insertPolicy = qtw.QComboBox.InsertAtTop)
        menu.addItem("0")
        menu.addItem("1")
        menu.addItem("2")
        menu.addItem("3")
        self.layout().addWidget(menu)


        button = qtw.QPushButton("Submit", clicked = lambda: check_number())
        self.layout().addWidget(button)

        def check_number():
            label.setText("You picked " + menu.currentText())

        self.show()

app = qtw.QApplication([])
mw = MainWindow()
app.exec_()