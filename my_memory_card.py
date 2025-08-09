from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
            QApplication, QWidget, QHBoxLayout,
            QVBoxLayout, QGroupBox, QRadioButton,
            QPushButton, QLabel, QButtonGroup)
from random import shuffle, randint

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
            self.question = question
            self.right_answer = right_answer
            self.wrong1 = wrong1
            self.wrong2 = wrong2
            self.wrong3 = wrong3

questions_list = [] 
questions_list.append(Question('The state language of Brazil', 'Portuguese', 'English', 'Spanish', 'Brazilian'))
questions_list.append(Question('Which color does not appear on the American flag?', 'Green', 'Red', 'White', 'Blue'))
questions_list.append(Question('A traditional residence of the Yakut people', 'Urasa', 'Yurt', 'Igloo', 'Hut'))
questions_list.append(Question('Which of these is the capital of indonesia', 'Jakarta', 'Jogja', 'surabaya', 'medan'))
questions_list.append(Question('Which of these team lost to totenham hotspurs in the final of the europa league?', 'Man U', 'Man city', 'Arsenal', 'Chelsea'))
questions_list.append(Question('Which of these teams that had never won the ucl?', 'Arsenal', 'Man u', 'real Madrid', 'Barca'))
questions_list.append(Question('Which of these countries has the most population?', 'China', 'India', 'USA', 'Indonesia'))
questions_list.append(Question('How many trophies has Arsenal, and Man u ', '0', '1', '2', '3'))
questions_list.append(Question('How many el  clasico did madrid win this season Real madrid', '0', '1', '2', '3'))
questions_list.append(Question('Who was the fifth president of indonesia', 'Megawati', 'Soekarno', 'Jokowi', 'Soeharto'))
questions_list.append(Question('What country has the most area of land?', 'Russia', 'America', 'canada', 'australia'))

app = QApplication([])

window = QWidget()
window.setWindowTitle('Memo Card')


btn_ok = QPushButton('Answer')
lb_question = QLabel('The hardest question in the world')

RadioGroupBox = QGroupBox("Answer options")
rbtn_1 = QRadioButton('1')
rbtn_2 = QRadioButton('2')
rbtn_3 = QRadioButton('3')
rbtn_4 = QRadioButton('4')

RadioGroup = QButtonGroup()
RadioGroup.addButton(rbtn_1)
RadioGroup.addButton(rbtn_2)
RadioGroup.addButton(rbtn_3)
RadioGroup.addButton(rbtn_4)

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()
layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)
RadioGroupBox.setLayout(layout_ans1)

AnsGroupBox = QGroupBox("Test result")
lb_Result = QLabel('are you correct or not?')
lb_Correct = QLabel('the answer will be here')
layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result, alignment=(Qt.AlignLeft | Qt.AlignTop))
layout_res.addWidget(lb_Correct, alignment=Qt.AlignHCenter, stretch=2)
AnsGroupBox.setLayout(layout_res)

layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()

layout_line1.addWidget(lb_question, alignment=(Qt.AlignHCenter | Qt.AlignVCenter))
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)
AnsGroupBox.hide()

layout_line3.addStretch(1)
layout_line3.addWidget(btn_ok, stretch=2)
layout_line3.addStretch(1)

layout_card = QVBoxLayout()

layout_card.addLayout(layout_line1, stretch=2)
layout_card.addLayout(layout_line2, stretch=8)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch=1)
layout_card.addStretch(1)
layout_card.setSpacing(5)

def show_result():
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_ok.setText('Next question')

def show_question():
    RadioGroupBox.show()
    AnsGroupBox.hide()
    btn_ok.setText('Answer')
    RadioGroup.setExclusive(False)
    rbtn_1.setChecked(False)
    rbtn_2.setChecked(False)
    rbtn_3.setChecked(False)
    rbtn_4.setChecked(False)
    RadioGroup.setExclusive(True)

answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

def ask(q: Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    lb_question.setText(q.question)
    lb_Correct.setText(q.right_answer)
    show_question()

def show_correct(res):
    lb_Result.setText(res)
    show_result()

def check_answer():
    if answers[0].isChecked():
        show_correct('Correct')
        window.score += 1
        print('Statistics\n-Total questions: ', window.total, '\n-Right answers:', window.score)
        print('Rating: ', (window.score/window.total*100), '%')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            # an incorrect answer!
            show_correct('Incorrect!')
            print('Rating: ', (window.score/window.total*100), '%')

def next_question():
    window.total += 1
    print('Statistics\n-Total questions: ', window.total, '\n-Right answers:', window.score)
    cur_question = randint(0, len(questions_list) - 1)
    q = questions_list[cur_question]
    ask(q)


def click_OK():
    if btn_ok.text() == 'Answer':
        check_answer()
    else:
        next_question()

window.setLayout(layout_card)

window.score = 0
window.total = 0

btn_ok.clicked.connect(click_OK)
next_question()

window.resize(400, 300)
window.show()
app.exec()







