import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QCheckBox, QPushButton, QVBoxLayout, QHBoxLayout, QWidget

class CheckBoxApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Check Box Example")

        # 메인 윈도우 설정
        vbox = QVBoxLayout()

        # 첫번째 라인에 등록될 체크 박스들.. 가로로 등록 (QHBox)
        hbox1 = QHBoxLayout()
        self.cb1_1 = QCheckBox('1', self)
        self.cb1_2 = QCheckBox('2', self)
        self.cb1_3 = QCheckBox('3', self)
        # 1, 2, 3 이라는 체크 박스 생성 후 위젯 등록
        hbox1.addWidget(self.cb1_1)
        hbox1.addWidget(self.cb1_2)
        hbox1.addWidget(self.cb1_3)
        # 가로로 등록한 위젯 묶음을 메인 윈도우 박스(QV = 세로형)에 등록
        vbox.addLayout(hbox1)

        # 두번째 라인
        hbox2 = QHBoxLayout()
        self.cb2_1 = QCheckBox('4', self)
        self.cb2_2 = QCheckBox('5', self)
        self.cb2_3 = QCheckBox('6', self)
        hbox2.addWidget(self.cb2_1)
        hbox2.addWidget(self.cb2_2)
        hbox2.addWidget(self.cb2_3)
        vbox.addLayout(hbox2)

        # 버튼 생성 및 액션 등록
        self.btn = QPushButton("출력", self)
        self.btn.clicked.connect(self.print_checked) # 버튼 등록 후 액션 정의
        vbox.addWidget(self.btn)

        # 전체 레이아웃 설정 (메인 윈도우 설정 완료)
        self.setLayout(vbox)

    def print_checked(self):
        check_values = []
        if self.cb1_1.isChecked():
            check_values.append(self.cb1_1.text())
        if self.cb1_2.isChecked():
            check_values.append(self.cb1_2.text())
        if self.cb1_3.isChecked():
            check_values.append(self.cb1_3.text())
        if self.cb2_1.isChecked():
            check_values.append(self.cb2_1.text())
        if self.cb2_2.isChecked():
            check_values.append(self.cb2_2.text())
        if self.cb2_3.isChecked():
            check_values.append(self.cb2_3.text())

        print("체크된 값은...", check_values)

def main():
    app = QApplication(sys.argv)
    window = CheckBoxApp()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()