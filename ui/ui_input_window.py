# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'input_window.ui'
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QLabel,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")

        self.verticalLayout.addWidget(self.label)

        self.comboBox = QComboBox(self.centralwidget)
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.addItem("")
        self.comboBox.setObjectName(u"comboBox")

        self.verticalLayout.addWidget(self.comboBox)

        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")

        self.verticalLayout.addWidget(self.label_2)

        self.comboBox_2 = QComboBox(self.centralwidget)
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.verticalLayout.addWidget(self.comboBox_2)

        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")

        self.verticalLayout.addWidget(self.label_3)

        self.comboBox_3 = QComboBox(self.centralwidget)
        self.comboBox_3.addItem("")
        self.comboBox_3.addItem("")
        self.comboBox_3.setObjectName(u"comboBox_3")

        self.verticalLayout.addWidget(self.comboBox_3)

        self.label_4 = QLabel(self.centralwidget)
        self.label_4.setObjectName(u"label_4")

        self.verticalLayout.addWidget(self.label_4)

        self.checkBox = QCheckBox(self.centralwidget)
        self.checkBox.setObjectName(u"checkBox")

        self.verticalLayout.addWidget(self.checkBox)

        self.checkBox_2 = QCheckBox(self.centralwidget)
        self.checkBox_2.setObjectName(u"checkBox_2")

        self.verticalLayout.addWidget(self.checkBox_2)

        self.checkBox_3 = QCheckBox(self.centralwidget)
        self.checkBox_3.setObjectName(u"checkBox_3")

        self.verticalLayout.addWidget(self.checkBox_3)

        self.checkBox_4 = QCheckBox(self.centralwidget)
        self.checkBox_4.setObjectName(u"checkBox_4")

        self.verticalLayout.addWidget(self.checkBox_4)

        self.checkBox_5 = QCheckBox(self.centralwidget)
        self.checkBox_5.setObjectName(u"checkBox_5")

        self.verticalLayout.addWidget(self.checkBox_5)

        self.pushButton = QPushButton(self.centralwidget)
        self.pushButton.setObjectName(u"pushButton")

        self.verticalLayout.addWidget(self.pushButton)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"budget:", None))
        self.comboBox.setItemText(0, QCoreApplication.translate("MainWindow", u"Low", None))
        self.comboBox.setItemText(1, QCoreApplication.translate("MainWindow", u"Medium", None))
        self.comboBox.setItemText(2, QCoreApplication.translate("MainWindow", u"High", None))

        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Project Type:", None))
        self.comboBox_2.setItemText(0, QCoreApplication.translate("MainWindow", u"Restaurant", None))
        self.comboBox_2.setItemText(1, QCoreApplication.translate("MainWindow", u"Store", None))
        self.comboBox_2.setItemText(2, QCoreApplication.translate("MainWindow", u"Service", None))
        self.comboBox_2.setItemText(3, QCoreApplication.translate("MainWindow", u"App", None))
        self.comboBox_2.setItemText(4, QCoreApplication.translate("MainWindow", u"Manufacturing", None))

        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Available Time:", None))
        self.comboBox_3.setItemText(0, QCoreApplication.translate("MainWindow", u"Full Time", None))
        self.comboBox_3.setItemText(1, QCoreApplication.translate("MainWindow", u"Part Time", None))

        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Skills:", None))
        self.checkBox.setText(QCoreApplication.translate("MainWindow", u"Cooking", None))
        self.checkBox_2.setText(QCoreApplication.translate("MainWindow", u"Design", None))
        self.checkBox_3.setText(QCoreApplication.translate("MainWindow", u"Programming", None))
        self.checkBox_4.setText(QCoreApplication.translate("MainWindow", u"Business", None))
        self.checkBox_5.setText(QCoreApplication.translate("MainWindow", u"Content", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"Generate Ideas", None))
    # retranslateUi

