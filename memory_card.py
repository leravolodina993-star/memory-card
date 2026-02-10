from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, 
    QHBoxLayout, QVBoxLayout, 
    QGroupBox, QRadioButton,  
    QPushButton, QLabel, QButtonGroup
)
import random

app = QApplication([])

# Главное окно
window = QWidget()
window.setWindowTitle('Memory Card')
window.resize(400, 300)
window.setStyleSheet('background-color: lightblue')

# Виджеты
question_Label = QLabel('Какой национальности не существует?')
btn_ok = QPushButton('Ответить')

# Группа переключателей (варианты ответа)
radio_group_box = QGroupBox('Варианты ответов')
btn_ok.setStyleSheet('background-color: green; color: white;')

rbtn_1 = QRadioButton('Энцы') 
rbtn_2 = QRadioButton('Смурфы')  
rbtn_3 = QRadioButton('Чульмцы') 
rbtn_4 = QRadioButton('Алеуты') 

# Группируем радиокнопки
radio_group = QButtonGroup()
radio_group.addButton(rbtn_1)
radio_group.addButton(rbtn_2)
radio_group.addButton(rbtn_3)
radio_group.addButton(rbtn_4)

# Layout для вариантов ответов
layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)
radio_group_box.setLayout(layout_ans1)

# группа для результата 
result_group_box = QGroupBox('Результаты теста:')
result_group_box.setStyleSheet('background-color: yellow')
result_label = QLabel('Правильно/Неправильно')
correct_answer_label = QLabel('Правильный ответ будет здесь')
stats_label = QLabel('Статистика: Всего вопросов: 0, верных ответов: 0')
stats_label.setAlignment(Qt.AlignCenter)

# лэйаут для результата 
result_layout = QVBoxLayout()  
result_layout.addWidget(result_label, alignment=Qt.AlignCenter) 
result_layout.addWidget(correct_answer_label, alignment=Qt.AlignCenter)
result_layout.addWidget(stats_label, alignment=Qt.AlignCenter)
result_group_box.setLayout(result_layout)
result_group_box.hide()

# Основной layout
layout_main = QVBoxLayout()
layout_main.addWidget(question_Label, alignment=Qt.AlignCenter)
layout_main.addWidget(radio_group_box)
layout_main.addWidget(result_group_box)
layout_main.addWidget(btn_ok, alignment=Qt.AlignCenter)

window.setLayout(layout_main)

# данные для вопросов
class Question:
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2 
        self.wrong3 = wrong3 
    
question_list = []
question_list.append(Question('Какой национальности не существует?', 'Смурфы', 'Энцы', 'Чульмцы', 'Алеуты')) 
question_list.append(Question('Государственный язык Бразилии', 'Португальский', 'Испанский', 'Бразильский', 'Итальянский'))
question_list.append(Question('Сколько планет в Солнечной системе?', '8', '9', '7', '10'))

# список хранения виджетов ответов
answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

#переменные статы
total_questions = 0
correct_answers = 0
used_questions = []

# функции 
def ask(q: Question):
    global correct_answer
    correct_answer = q.right_answer
    random.shuffle(answers)

    question_Label.setText(q.question) 

    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)
    show_question()

    update_stats()

def check_answer():
    global total_questions, correct_answers
    if answers[0].isChecked():
        show_correct('Правильно')
        correct_answers += 1
    else:
        show_correct('Неправильно')
    total_questions += 1
    update_stats()

def show_correct(res):
    result_label.setText(res)
    correct_answer_label.setText(f'Правильный ответ: {correct_answer}')
    show_result()

def show_result():
    radio_group_box.hide()
    result_group_box.show()
    btn_ok.setText('Следующий вопрос')

def show_question():
    result_group_box.hide()
    radio_group_box.show()
    btn_ok.setText('Ответить')
    radio_group.setExclusive(False)
    rbtn_1.setChecked(False) 
    rbtn_2.setChecked(False) 
    rbtn_3.setChecked(False) 
    rbtn_4.setChecked(False) 
    radio_group.setExclusive(True)

def start_test():
    if btn_ok.text() == 'Ответить':
        check_answer()
    else:
        next_question()

def next_question():
    if len(used_questions) >= len(question_list):
        used_questions.clear()
    available_questions = [i for i in range(len(question_list)) if i not in used_questions]
    if available_questions:
        question_index = random.choice(available_questions)
        used_questions.append(question_index)
        current_question = question_list[question_index]
        ask(current_question)
    else:
        used_questions.clear()
        next_question()
    
def update_stats():
    global total_questions, correct_answers
    if total_questions > 0:
        rating = (correct_answers / total_questions) * 100
        stats_label.setText(f'Статистика: Всего вопросов: {total_questions}, верных ответов: {correct_answers} ({rating:.1f}%)')
    else:
        stats_label.setText('Статистика: Всего вопросов: 0, верных ответов: 0')

btn_ok.clicked.connect(start_test)  

used_questions = []
next_question()

window.show()
app.exec_()
