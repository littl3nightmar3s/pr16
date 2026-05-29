import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from PySide6.QtCore import QTimer
from PySide6.QtGui import QPixmap
from ui import Ui_MainWindow

class CatClicker(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.setWindowTitle("Погладь кота!")
        self.count = 0
        # загрузка фото кота
        self.cat_normal = QPixmap("cat1.png")
        self.cat_happy = QPixmap("cat2.png")
        # установка картинок
        self.cat_image.setPixmap(self.cat_normal)
        self.cat_image.setScaledContents(True)

        self.facts = [
            "Кошки спят 16 часов в сутки",
            "У кошек 32 мышцы в каждом ухе",
            "Коты не чувствуют сладкий вкус",
            "Мурлыканье кошек может ускорять заживление костей",
            "Кошка может издавать около 100 разных звуков"
        ]

        # пороги для фактов
        self.thresholds = [10, 20, 30, 40, 50]
        self.shown_facts = set()

        self.pet_button.clicked.connect(self.pet_cat)

        self.update_count_label()
        self.update_info_label()

    def pet_cat(self):
        self.count += 1
        self.update_count_label()

        # проверка порога фактов
        threshold_reached = None
        for t in self.thresholds:
            if self.count == t and t not in self.shown_facts:
                threshold_reached = t
                break

        if threshold_reached is not None:
            # замена на кэт2
            self.cat_image.setPixmap(self.cat_happy)

            self.shown_facts.add(threshold_reached)
            index = self.thresholds.index(threshold_reached)
            fact = self.facts[index]
            self.fact_label.setText(f"{fact}")
            QTimer.singleShot(3000000, self.clear_stars_and_restore_cat)
        else:
            self.cat_image.setPixmap(self.cat_normal)

        self.update_info_label()

    def clear_stars_and_restore_cat(self):
        self.cat_image.setPixmap(self.cat_normal)

    def update_count_label(self):
        self.count_label.setText(f"Поглаживаний: {self.count}")

    def update_info_label(self):
        remaining = [t for t in self.thresholds if t not in self.shown_facts]
        if remaining:
            next_threshold = min(remaining)
            need = next_threshold - self.count
            if need > 0:
                self.info_label.setText(f"До следующего факта: {need} поглаживаний!")
            else:
                self.info_label.setText(f"Нажми ещё чтобы получить факт!")
        else:
            self.info_label.setText("Все факты получены и кот счастлив")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CatClicker()
    window.show()
    sys.exit(app.exec())