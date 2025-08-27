from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication,QWidget,QPushButton,QRadioButton,QLabel,QVBoxLayout,QGroupBox,QHBoxLayout
class Question():
    def __init__(self,question,rightAnswer,incorrest1,incorrest2,incorrest3):
        self.question=question
        self.rightAnswer=rightAnswer
        self.incorrest1=incorrest1
        self.incorrest2=incorrest2
        self.incorrest3=incorrest3
win = 0
app = QApplication([])
labelRes = QLabel()
window=QWidget()
window.setWindowTitle("Memory Card")
LabelQuestion=QLabel("------")
submit=QPushButton("Submit Answer")
radioGroup = QGroupBox("Option")
rb1=QRadioButton("A1")
rb2=QRadioButton("A2")
rb3=QRadioButton("A3")
rb4=QRadioButton("A4")
answers= rb1,rb2,rb3,rb4
def showQuestion():
    radioGroup.hide()
    radioGroup.show()
radioV1 = QVBoxLayout()
radioV2 = QVBoxLayout()
radioH1 = QHBoxLayout()
radioV1.addWidget(rb1)
radioV1.addWidget(rb2)
radioV2.addWidget(rb3)
radioV2.addWidget(rb4)
radioH1.addLayout(radioV1)
radioH1.addLayout(radioV2)
radioGroup.setLayout(radioH1)
MainV=QVBoxLayout()
MainV.addWidget(LabelQuestion)
MainV.addWidget(radioGroup)
MainV.addWidget(submit)
window.setLayout(MainV)
LabelCorrect= QLabel("...")
labelResult = QLabel("...")
radioV1.addWidget(labelResult)
radioH1.addWidget(labelResult)

answerGroup = QGroupBox("Results")
qlist= list()
qlist.append(Question("q1","a1","a2","a3","q4"))
qlist.append(Question("q1","a1","a2","a3","q4"))
qlist.append(Question("q1","a1","a2","a3","q4"))
qlist.append(Question("q1","a1","a2","a3","q4"))
qlist.append(Question("q1","a1","a2","a3","q4"))
window.show()
app.exec_()

 
