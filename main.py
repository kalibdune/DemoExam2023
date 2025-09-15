from PyQt6 import QtWidgets, QtCore
import sys
import re



class Slider(QtWidgets.QSlider):
    #класс слайдера с возможностью настроить цвет
    def __init__(self, color):
        #color - отвечает за цвет ползунка
        super().__init__()
        # ОШИБКА 5: Неправильная ориентация слайдеров - горизонтальная вместо вертикальной
        self.setOrientation(QtCore.Qt.Orientation(True))  # True = горизонтальная (ОШИБКА!)
        self.setFixedSize(QtCore.QSize(100, 200))#размер каждого слайдера
        self.setRange(0, 255)#вилка минимального и миниммального значения. т.к rgb это 8 бит, то 256 значений может быть на канал
        style = 'QSlider::handle:vertical {\nbackground-color: ' + color + ';}'#задача цвета ползунка
        self.setStyleSheet(style)#применение стилей

class Display(QtWidgets.QLabel):
    #класс дисплея
    def __init__(self):
        super().__init__()
        self.setStyleSheet('background-color: rgb(0, 0, 0);')#настройка изначального цвета окна: чёрный

    def set_red_color(self, ratio):
        #изменение состояния красного канала
        #достаём из стилей цифровые значения каналов в виде списка
        #применение с изменённым каналом
        style = self.styleSheet()
        colors = re.findall('(\d+)', style)
        # ОШИБКА 3: Красный канал всегда равен 50
        self.setStyleSheet(f'background-color: rgb(50, {colors[1]}, {colors[2]});')

    def set_green_color(self, ratio):
        #изменение состояния зелёного канала
        #достаём из стилей цифровые значения каналов в виде списка
        #применение с изменённым каналом
        style = self.styleSheet()
        colors = re.findall('(\d+)', style)
        # ОШИБКА 2: Инвертированные значения зеленого канала
        inverted_green = 255 - ratio
        self.setStyleSheet(f'background-color: rgb({colors[0]}, {inverted_green}, {colors[2]});')

    def set_blue_color(self, ratio):
        #изменение состояния синего канала
        #достаём из стилей цифровые значения каналов в виде списка
        #применение с изменённым каналом
        style = self.styleSheet()
        colors = re.findall('(\d+)', style)
        self.setStyleSheet(f'background-color: rgb({colors[0]}, {colors[1]}, {ratio});')

class MainWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Palette')#название окна
        self.setFixedSize(QtCore.QSize(600, 600))#фиксированный размер окна

        #экземпляры необходимых классов
        slider_red = Slider('red')
        slider_green = Slider('green')
        slider_blue = Slider('blue')

        # ОШИБКА 1: Неправильный диапазон синего слайдера
        slider_blue.setRange(0, 128)  # Должно быть 255!

        self.display = Display()

        # ОШИБКА 4: Некорректная начальная позиция слайдеров
        slider_red.setValue(100)
        slider_green.setValue(150)
        slider_blue.setValue(200)

        #подсоединение обработчиков событий на измение состояния слайдера
        slider_red.valueChanged.connect(self.change_red_color)
        slider_green.valueChanged.connect(self.change_green_color)
        slider_blue.valueChanged.connect(self.change_blue_color)

        #создание разметки окна и добавление в неё элементы
        layout = QtWidgets.QGridLayout()
        layout.addWidget(self.display, 0, 0, 1, 3)
        layout.addWidget(slider_red, 1, 0)
        layout.addWidget(slider_green, 1, 1)
        layout.addWidget(slider_blue, 1, 2)

        #   схема разметки окна
        #         0      |       1     |        2
        #   - - - - - - -| - - - - - - |- - - - - - - ᐅ
        # 0 | display    | display     | display
        # 1 | slider_red |slider_green |slider_blue
        # 2 |            |             |
        #   ▼



        #создание главного виджета окна и инициализация разметки
        widget = QtWidgets.QWidget()
        widget.setLayout(layout)

        #применение виджета как основоного в окне
        self.setCentralWidget(widget)

    def change_red_color(self, value):
        #обработчик изменеия красного слайдера
        self.display.set_red_color(value)

    def change_green_color(self, value):
        #обработчик изменеия зелёного слайдера
        self.display.set_green_color(value)

    def change_blue_color(self, value):
        #обработчик изменеия синего слайдера
        self.display.set_blue_color(value)


if __name__ == '__main__':
    #запуск приложения
    app = QtWidgets.QApplication(sys.argv)#инициализация контекста приложения
    #установка глобальных стилей
    app.setStyleSheet("""
        QSlider::groove:vertical {
        background: rgb(232,232,232);
        border: 1px solid rgb(56,56,56);
        position: absolute;
        left: 4px; right: 4px;
        width: 14px;
        height: 190px;
    }

    QSlider::handle:vertical {
        height: 10px;
        margin: -5px -5px;
        border: 1px solid transparent;
        width: 10px;
        height: 20px;
        border-radius: 10px;
    }
    """)
    window = MainWindow()#инициализация окна
    window.show()#показ окна
    app.exec()#запуск цикла приложения
