from PyQt5.QtCore import*
from PyQt5.QtWidgets import*
from random import*

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Memory Card')
main_win.resize(500, 400)
llabel = QLabel('Какой национальности не существует?')
button = QPushButton('Ответить')
v_line = QVBoxLayout()

def show_result():
    RadioGroupBox.hide()
    AnswerGroupBox.show()
    l2label.show()

    
RadioGroupBox = QGroupBox('Варианты ответов')

rbtn_1 = QRadioButton('Энцы')
rbtn_2 = QRadioButton('Смурфы')
rbtn_3 = QRadioButton('Чулымцы')
rbtn_4 = QRadioButton('Алеуты')

layout_ans1 = QHBoxLayout()
layout_ans2 = QHBoxLayout()
layout_ans3 = QHBoxLayout()

but = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]
def ask(quest, real_ans, v2, v3, v4):
    shuffle(but)

def check_answer():
    if but[0]:
        show_correct('Правильно')
    else:
        show_correct('Неверно')

def show_correct(res):
    RadioGroupBox.show()
    AnswerGroupBox.hide()

def maybe_result_maybe_ne():
    if button.text() == "Ответить":
        show_result()
        button.setText("Следующий вопрос")
    else: 
        show_correct()
        button.setText("Ответить")

l2label = QLabel('прав ты или нет?')
l2label.hide()
AnswerGroupBox = QGroupBox('Результат теста')
AnswerGroupBox.hide()

layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)
layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)

v_line.addWidget(llabel)
v_line.addWidget(l2label)
v_line.addWidget(RadioGroupBox)
v_line.addWidget(AnswerGroupBox)
v_line.addWidget(button ,alignment = Qt.AlignCenter)
main_win.setLayout(v_line)

button.clicked.connect(maybe_result_maybe_ne)

# main_win.setLayout(layout_ans1)
main_win.show()
app.exec_()