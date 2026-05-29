import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from currency_converter import CurrencyConverter
from ui import Ui_MainWindow

class CurrencyConv(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.initUI()
        self.pushButton.clicked.connect(self.converter)

    # текст в текстбоксах
    def initUI(self):
        self.setWindowTitle("Конвертер валют")
        self.input_cur.setPlaceholderText("Из валюты")
        self.input_sum.setPlaceholderText("Сколько")
        self.output_cur.setPlaceholderText("В валюту")
        self.output_sum.setPlaceholderText("Итого")

    def converter(self):
        # получаем данные
        from_cur = self.input_cur.text().upper().strip()
        to_cur = self.output_cur.text().upper().strip()
        try:
            amount = float(self.input_sum.text())
        except ValueError:
            self.output_sum.setText("Ошибка: введите число")
            return

        if not from_cur or not to_cur:
            self.output_sum.setText("Укажите валюты")
            return

        # конвертируем
        try:
            c = CurrencyConverter()
            result = c.convert(amount, from_cur, to_cur)
            self.output_sum.setText(f"{result:.2f}")
        except Exception as e:
            self.output_sum.setText("Ошибка конвертации")

if __name__ == "__main__":
    app = QApplication([])
    window = CurrencyConv()
    window.show()
    sys.exit(app.exec())