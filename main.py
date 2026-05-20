import sys
import webbrowser
from PySide6.QtWidgets import QApplication, QMainWindow
from ui.ui_input_window import Ui_MainWindow
from ui.ui_results_window import Ui_MainWindow as Ui_ResultsWindow
from logic.filter import filter_ideas

class InputWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.generate)

    def generate(self):
        budget = self.ui.comboBox.currentText()
        project_type = self.ui.comboBox_2.currentText()
        time = self.ui.comboBox_3.currentText()

        selected_skills = []
        if self.ui.checkBox.isChecked():
            selected_skills.append("Cooking")
        if self.ui.checkBox_2.isChecked():
            selected_skills.append("Design")
        if self.ui.checkBox_3.isChecked():
            selected_skills.append("Programming")
        if self.ui.checkBox_4.isChecked():
            selected_skills.append("Business")
        if self.ui.checkBox_5.isChecked():
            selected_skills.append("Content")

        ideas = filter_ideas(budget, project_type, time, selected_skills)

        self.results = ResultsWindow(ideas)
        self.results.show()

class ResultsWindow(QMainWindow):
    def __init__(self, ideas):
        super().__init__()
        self.ui = Ui_ResultsWindow()
        self.ui.setupUi(self)
        self.ideas = ideas
        self.load_ideas()

    def load_ideas(self):
        if len(self.ideas) > 0:
            self.ui.label.setText(self.ideas[0]['name'])
            self.ui.label_2.setText(self.ideas[0]['description'])
            self.ui.label_3.setText(self.ideas[0]['reason'])
        if len(self.ideas) > 1:
            self.ui.label_4.setText(self.ideas[1]['name'])
            self.ui.label_5.setText(self.ideas[1]['description'])
            self.ui.label_6.setText(self.ideas[1]['reason'])
        if len(self.ideas) > 2:
            self.ui.label_7.setText(self.ideas[2]['name'])
            self.ui.label_8.setText(self.ideas[2]['description'])
            self.ui.label_9.setText(self.ideas[2]['reason'])

        for btn in [self.ui.pushButton, self.ui.pushButton_2, self.ui.pushButton_3]:
            btn.clicked.connect(
                lambda: webbrowser.open("http://127.0.0.1:8000/input/")
            )

if __name__ == "__main__":
    app = QApplication(sys.argv)
    with open("style.qss", "r") as f:
        app.setStyleSheet(f.read())
    window = InputWindow()
    window.show()
    sys.exit(app.exec())