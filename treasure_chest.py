from PyQt5.Qt import *
import sys
import time
import requests
import random
from fake_useragent import UserAgent
import json
import random
from moviepy.editor import *
from lxml import etree

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.label = None
        self.timerId = '0'
        self.setWindowTitle('Treasure chest')
        self.resize(500,500)
        self.setup_ui()
        self.move(50,100)
        self.timer_id = self.startTimer(1000)
        #窗口调整
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setWindowOpacity(0.98)
        #窗口拖拽
        self.flagMove = False

    def setup_ui(self):
        self.QObject_test()
        self.timerCount()
        self.buttons()
        self.labelSet()
        self.background()

    def background(self):
        palette = self.palette()
        pixmap = QPixmap('./image/background.png')  # 替换为你的图片文件名
        if not pixmap.isNull():
            pixmap = pixmap.scaled(self.size(), Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
            palette.setBrush(QPalette.Window, QBrush(pixmap))
            self.setPalette(palette)
        else:
            print("无法加载背景图片，请检查图片路径和文件名。")

    # 样式导入
    def QObject_test(self):
        try:
            with open('./qssTest/QLabel.qss', 'r') as f:
                style = f.read()
                qApp.setStyleSheet(style)
        except FileNotFoundError:
            print('未找到qss文件！')
        except Exception as e:
            print(f"加载样式表时出现错误: {e}")

    #设计时间
    def timerCount(self):
        self.label = QLabel(self)
        self.label.setObjectName('notice')
        self.label.setText('您已使用'+self.timerId+'秒')

    def resizeEvent(self, evt):
        self.label.move(0, self.height() - self.label.height())
        self.close_btn.move(self.width()-30,0)
        self.mini_btn.move(self.width()-90,0)
        self.max_btn.move(self.width()-60,0)
        self.labelset.resize(self.width(),30)

    def timerEvent(self,e):
        self.timerId = int(self.timerId) + 1
        if int(self.timerId) <60:
            self.label.setText('您已使用'+str(self.timerId)+'秒')
        else:
            self.second = self.timerId % 60
            self.minute = self.timerId //60
            self.label.setText('您已使用' + str(self.minute) + '分'+ str(self.second)+'秒')
        self.label.adjustSize()

    def showEvent(self,e):
        self.label.move(0, self.height() - self.label.height())
        self.label.setToolTip('使用时间计时器')
        self.label.setToolTipDuration(3000)

        self.close_btn.move(self.width()-30,0)
        self.mini_btn.move(self.width()-90,0)
        self.max_btn.move(self.width()-60,0)

    #窗口最大最小化的添加------------------------------
    def labelSet(self):
        self.labelset = QLabel(self)
        self.labelset.setObjectName('labelSet')
        self.labelset.resize(self.width(),30)
        self.labelset.lower()
        self.labelset.setStyleSheet('background-color: #F0F8FF;')

    def buttons(self):
        #标题
        self.labelText = QLabel(self)
        self.labelText.setObjectName('text')
        self.labelText.setText('Treasure chest')
        self.labelText.move(3,6)

        #关闭按钮
        self.close_btn = btn()
        self.close_btn.setParent(self)
        self.close_btn.setText('✕')
        self.close_btn.clicked.connect(self.close)

        #最小化按钮
        self.mini_btn = btn()
        self.mini_btn.setParent(self)
        self.mini_btn.setText('—')
        self.mini_btn.clicked.connect(self.showMinimized)

        #最大化
        def maxBtn():
            if self.isMaximized():
                self.showNormal()
                self.max_btn.setText('■')

            else:
                self.showMaximized()
                self.max_btn.setText('◻')
        self.max_btn = btn()
        self.max_btn.setParent(self)
        self.max_btn.setText('■')
        self.max_btn.clicked.connect(maxBtn)

    def mousePressEvent(self,e):
        if e.button() == Qt.LeftButton and e.pos().y()<30:
            self.flagMove = True
            #窗口坐标
            self.move_x = self.x()
            self.move_y = self.y()
            #鼠标坐标
            self.origin_x = e.globalX()
            self.origin_y = e.globalY()

    def mouseMoveEvent(self,e):
        if self.flagMove:
            moveX = e.globalX() - self.origin_x
            moveY = e.globalY() - self.origin_y
            destX = self.move_x + moveX
            destY = self.move_y + moveY
            self.move(destX, destY)

    def mouseReleaseEvent(self,e):
        self.flagMove = False

class btn(QPushButton):
    def __init__(self):
        super().__init__()
        self.resize(30,30)
        self.setStyleSheet('background-color:transparent;')
        # transparent
        self.setMouseTracking(True)

    def mouseMoveEvent(self, e):
        self.setStyleSheet('background-color:#FF9999;')

    def leaveEvent(self, e):
        self.setStyleSheet('background-color:transparent;')

class btnFunction(QPushButton):
    def __init__(self):
        super().__init__()
        self.resize(150,50)
        self.setFlat(True)
        self.setAutoDefault(True)

class mainMenu(Window):
    def __init__(self):
        super().__init__()
        self.setup_ui1()
        self.calF = calFunction()
        self.tranS = transFunction()
        self.downL = downFunction()

    #不可以和父类函数重名，存在重复调用！！！！
    def setup_ui1(self):
        self.calBtn()
        self.transBtn()
        self.download_B()

    def calBtn(self):
        def cal_func():
            if not self.calF.isVisible():  # 新增：判断窗口是否不可见
                self.calF.show()  # 新增：显示窗口
            else:
                self.calF.hide()  # 新增：隐藏窗口

        calculator = btnFunction()
        calculator.setParent(self)
        calculator.setText('calculator')
        calculator.setObjectName('notice1')
        calculator.move(50,50)
        calculator.clicked.connect(cal_func)

    def transBtn(self):
        def transBtn():
            if not self.tranS.isVisible():
                self.tranS.show()
            else:
                self.tranS.hide()

        translate = btnFunction()
        translate.setParent(self)
        translate.setText('Translate')
        translate.setObjectName('notice1')
        translate.move(50, 120)
        translate.clicked.connect(transBtn)

    def download_B(self):
        def downBtn():
            if not self.downL.isVisible():
                self.downL.show()
            else:
                self.downL.hide()

        translate = btnFunction()
        translate.setParent(self)
        translate.setText('download_b')
        translate.setObjectName('notice1')
        translate.move(50, 190)
        translate.clicked.connect(downBtn)

#计算器按钮样式-计算器功能
class claButton(QPushButton):
    def __init__(self):
        super().__init__()
        self.resize(40,40)
class calFunction(Window):
    def __init__(self):
        super().__init__()
        self.lineCalculator = None
        self.move(600, 100)
        self.labelText.setText('Calculator')
        self.raise_()
        self.lineCal()
        self.create_buttons()

    def lineCal(self):
        self.lineCalculator = QLineEdit(self)
        self.lineCalculator.move(110, 100)
        self.lineCalculator.resize(190, 30)
        self.lineCalculator.setReadOnly(True)
        self.lineCalculator.setAlignment(Qt.AlignRight)

    def create_buttons(self):
        button_info =[('7', 110, 200), ('8', 160, 200), ('9', 210, 200),
                      ('*', 260, 200), ('4', 110, 250), ('5', 160, 250),
                      ('6', 210, 250), ('-', 260, 250), ('1', 110, 300),
                      ('2', 160, 300), ('3', 210, 300), ('+', 260, 300),
                      ('0', 110, 350), ('=', 260, 350), ('.', 210, 350),
                      ('⇠', 260, 150), ('C', 110,150) , ('%',160,150),
                      ('/',210,150)]
        for text, x, y in button_info:
            btn_cal = claButton()
            btn_cal.setParent(self)
            btn_cal.setText(text)
            if btn_cal.text() == '0':
                btn_cal.resize(90,40)
            btn_cal.move(x, y)
            btn_cal.setObjectName('claButton')
            if text.isdigit() or text == '.':
                btn_cal.clicked.connect(lambda _, t=text: self.add_to_line(t))
            elif text in ('+', '-', '*','/','%'):
                btn_cal.clicked.connect(lambda _, t=text: self.add_operator(t))
            elif text == '=':
                btn_cal.clicked.connect(self.calculate)
            elif text == '⇠':
                btn_cal.clicked.connect(self.div_to_line)
            elif text == 'C':
                btn_cal.clicked.connect(self.calBlank)

    def calBlank(self):
        self.lineCalculator.setText('')

    def div_to_line(self):
        current_text = self.lineCalculator.text()
        self.lineCalculator.setText(current_text[:-1])

    def add_to_line(self, text):
        if self.lineCalculator.text() == 'Error':
            self.calBlank()
        current_text = self.lineCalculator.text()
        self.lineCalculator.setText(current_text + text)

    def add_operator(self, operator):
        if self.lineCalculator.text() == 'Error':
            self.calBlank()
        current_text = self.lineCalculator.text()
        if current_text and current_text[-1] not in ('+', '-', '*','/'):
            self.lineCalculator.setText(current_text + operator)

    def calculate(self):
        expression = self.lineCalculator.text()
        try:
            result = eval(expression)
            self.lineCalculator.setText(str(result))
        except (SyntaxError, ZeroDivisionError):
            self.lineCalculator.setText('Error')
#翻译功能
class transFunction(Window):
    def __init__(self):
        super().__init__()
        self.move(600,100)
        self.labelText.setText('Translator')
        self.setup_ui2()

    def setup_ui2(self):
        self.create_label()
        self.create_QLine()
        # self.getSource()
        self.createBtn()
    def getSource(self):
        url = 'https://ifanyi.iciba.com/index.php?c=trans'
        word = self.lineChinese.text()
        headers = {
            'User-Agent':UserAgent().random,
            'Referer': 'https://www.iciba.com/'
        }
        post_data = {
            'from': 'zh',
            'to': 'en',
            'q':word
        }
        res = requests.post(url, headers = headers ,data = post_data)
        res2 = json.loads(res.text)
        # print(res2)
        self.lineEnglish.setText(str(res2['out']))
        # self.lineEnglish.adjustSize()

    def create_label(self):
        self.labelChinese = QLabel(self)
        self.labelChinese.setText('中文')
        self.labelChinese.move(100,165)
        self.labelChinese.setObjectName('trans')

        self.labelEnglish = QLabel(self)
        self.labelEnglish.setText('英文')
        self.labelEnglish.move(100,265)
        self.labelEnglish.setObjectName('trans')

    def create_QLine(self):
        self.lineChinese = QLineEdit(self)
        self.lineChinese.resize(190, 30)
        self.lineChinese.move(190,160)
        self.lineChinese.setObjectName('line')

        self.lineEnglish = QLineEdit(self)
        self.lineEnglish.resize(190, 30)
        self.lineEnglish.move(190,260)
        self.lineEnglish.setObjectName('line')
        self.lineEnglish.setReadOnly(True)

    def createBtn(self):
        self.btnTest = QPushButton(self)
        self.btnTest.setText('Test')
        self.btnTest.move(50,50)
        self.btnTest.clicked.connect(self.getSource)

class downFunction(Window):
    def __init__(self):
        super().__init__()
        self.move(600,100)
        self.labelText.setText('Download_B')
        self.setup_ui3()

    def setup_ui3(self):
        self.labelCreate()

    def labelCreate(self):
        labelUrl = QLabel(self)
        labelUrl.setText('URL:')
        labelUrl.setObjectName('trans')
        labelUrl.move(100,160)
        labelUrl.resize(50,30)

        self.lineUrl = QLineEdit(self)
        self.lineUrl.resize(200, 30)
        self.lineUrl.move(160,160)

        #下载视频
        self.btnClicked = QPushButton(self)
        self.btnClicked.setText('Download')
        self.btnClicked.move(100,260)
        self.btnClicked.clicked.connect(self.down)

    def down(self):
        # url = self.lineUrl.text()
        # headers = {
        #     'User-Agent':UserAgent().random,
        #     'Referer' : 'https://www.bilibili.com/'
        #     'Cookie' : 'buvid_fp=2a0f9c90d71d621633229fe7306e1150; buvid4=16A45DDC-9699-A4A1-3432-2E296ADB02B570866-024090304-0KlRZB%2Fh1CKVCqDfj%2FrO6g%3D%3D; rpdid=|(umllm~u|)J0Ju~klJJY|~u; buvid3=9E5BEC25-FDB4-7E00-8467-694700BF2E6228020infoc; b_nut=1741355528; header_theme_version=CLOSE; enable_web_push=DISABLE; enable_feed_channel=ENABLE; DedeUserID=282795231; DedeUserID__ckMd5=ab238438ec0a040a; CURRENT_QUALITY=125; bp_t_offset_282795231=1049614974063738880; b_lsid=26C11A15_19651DEACD7; _uuid=6A836D54-EA10B-4B18-10F1E-19510BE4CF7EF69919infoc; home_feed_column=4; browser_resolution=1102-914; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NDUzODk0NzEsImlhdCI6MTc0NTEzMDIxMSwicGx0IjotMX0.mJFsTq7IanfYtotXYDokT2mW5jGzOHxqdsB6Vn6GIok; bili_ticket_expires=1745389411; SESSDATA=2c98d709%2C1760682271%2C2a286%2A41CjCkU4JPMeulupTSIpP0yKTuYztBlNUqd5a7rRQucNh0E5B6Gjn90Nush7-8jyir_90SVko1WWNrVGhjMkRZLVZubGZWZDFieXJZM3VrZG4xWmV4TGpNaHRVVlZfWkg3ZTJacHdtcFFITDFzeEtaZ3pMUEpHa18tdHRQSVpoWElveVI3MGY4MkhBIIEC; bili_jct=ecf1ae5539718cd68850f552ec6bac2f; sid=73l8220c; CURRENT_FNVAL=4048'
        # }
        # res = requests.get(url, headers = headers)
        # html = etree.HTML(res.text)
        # links = html.xpath("")
        pass

if __name__ == '__main__':
    app = QApplication(sys.argv)

    winMain = mainMenu()
    winMain.show()

    sys.exit(app.exec_())