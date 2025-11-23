import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QCheckBox, QPushButton, QVBoxLayout, QHBoxLayout, QWidget

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Checkbox Example")

        # 질문 레이블 추가
        # Label 에 텍스트를 Display
        question_label = QLabel("당신의 고향은 광주입니까?")

        # 체크박스 생성
        self.checkbox_yes = QCheckBox("YES")
        self.checkbox_no = QCheckBox("NO")

        # 푸쉬 버튼 생성
        self.button = QPushButton("Print") # 버튼 이름
        # 버튼 클릭 시 이벤트 연결
        self.button.clicked.connect(self.print_selection)

        # 레이아웃 설정
        layout = QHBoxLayout() # 가로
        layout.addWidget(question_label) # 질문 라벨 등록
        layout.addWidget(self.checkbox_yes)
        layout.addWidget(self.checkbox_no)
        layout.addWidget(self.button)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    # 버튼 클릭 시 액션
    def print_selection(self):
        user = []
        if self.checkbox_yes.isChecked():
            user.append("YES")
        if self.checkbox_no.isChecked():
            user.append("NO")
        print("Select values...", user)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())