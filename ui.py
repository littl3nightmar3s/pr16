# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'converter2.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QLabel, QMainWindow, QPushButton,
    QSizePolicy, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(560, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFB347;\n"
"    border-radius: 20px;\n"
"    font: bold 14pt;\n"
"    color: white;\n"
"    padding: 10px;\n"
"}\n"
"QPushButton:pressed {\n"
"    background-color: #FF8C00;\n"
"}")
        self.pet_button = QPushButton(self.centralwidget)
        self.pet_button.setObjectName(u"pet_button")
        self.pet_button.setGeometry(QRect(160, 540, 161, 51))
        self.count_label = QLabel(self.centralwidget)
        self.count_label.setObjectName(u"count_label")
        self.count_label.setGeometry(QRect(10, 10, 191, 41))
        self.count_label.setStyleSheet(u"background-color: #FF8C00;\n"
"font: 12pt \"Comic Sans MS\";\n"
"")
        self.fact_label = QLabel(self.centralwidget)
        self.fact_label.setObjectName(u"fact_label")
        self.fact_label.setGeometry(QRect(10, 90, 411, 61))
        self.fact_label.setStyleSheet(u"background-color: #FF8C00;\n"
"font: 12pt \"Comic Sans MS\";\n"
"")
        self.info_label = QLabel(self.centralwidget)
        self.info_label.setObjectName(u"info_label")
        self.info_label.setGeometry(QRect(210, 10, 321, 41))
        self.info_label.setStyleSheet(u"background-color: #FF8C00;\n"
"font: 12pt \"Comic Sans MS\";\n"
"")
        self.cat_image = QLabel(self.centralwidget)
        self.cat_image.setObjectName(u"cat_image")
        self.cat_image.setGeometry(QRect(60, 160, 411, 361))
        self.cat_image.setPixmap(QPixmap(u"cat1.png"))
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.pet_button.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0433\u043b\u0430\u0434\u044c \u043c\u0435\u043d\u044f", None))
        self.count_label.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0433\u043b\u0430\u0436\u0438\u0432\u0430\u043d\u0438\u0439: 0", None))
        self.fact_label.setText(QCoreApplication.translate("MainWindow", u"\u0422\u0443\u0442 \u0431\u0443\u0434\u0443\u0442 \u0444\u0430\u043a\u0442\u044b \u043e \u043a\u043e\u0442\u0438\u043a\u0430\u0445", None))
        self.info_label.setText(QCoreApplication.translate("MainWindow", u"\u0414\u043e \u0441\u043b\u0435\u0434\u0443\u044e\u0449\u0435\u0433\u043e \u0444\u0430\u043a\u0442\u0430: 10", None))
        self.cat_image.setText("")
    # retranslateUi

