import sys
import json
import os

from PyQt6.QtCore import QSize, Qt
from PyQt6.QtGui import QPixmap, QImage, QFont, QFontDatabase, QIcon, QPainter, QColor
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QPushButton,
    QLabel,
    QPlainTextEdit,
)

from PIL import Image


def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


page = 1

try:
    with open("data.json", "x") as file:
        first_page = {"text": "", "page": page}
        file.write(json.dumps([first_page]))
        data = [first_page]
except FileExistsError:
    with open("data.json", "r") as file:
        data = json.load(file)
        if isinstance(data, dict):
            data = [data]


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Setup Windows Frameless and Transparency features
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)

        # Background Book PNG Engine (Mounted directly to 'self')
        image = Image.open(resource_path("assets/book.png"))
        bbox = image.getbbox()
        book = image.crop(bbox)
        res = book.resize((400, 600), Image.Resampling.NEAREST)
        res = res.convert("RGBA")
        
        label = QLabel(self)
        res_to_img = res.tobytes("raw", "RGBA")
        qimage = QImage(res_to_img, res.width, res.height, QImage.Format.Format_RGBA8888)
        pixmap = QPixmap(qimage)
        label.setPixmap(pixmap)
        label.setScaledContents(True)
        self.setCentralWidget(label)
        self.resize(pixmap.width(), pixmap.height())
        
        # Rigidly define the window canvas size
        self.resize(pixmap.width(), pixmap.height())
        label.resize(pixmap.width(), pixmap.height())

        # TEXT INPUT (Mounted directly to 'self')
        self.textBox = QPlainTextEdit(self)
        self.textBox.setPlainText(data[page - 1]["text"])
        self.textBox.textChanged.connect(self.textControl)
        self.textBox.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
        self.textBox.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.textBox.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.textBox.move(50, 50)
        self.textBox.resize(300, 480)
        self.textBox.setStyleSheet("""
            QPlainTextEdit {
                background: transparent;
                border: none;
                outline: none;
                font-size: 20px;
                color: #303030;
            }
        """)
        self.textBox.setFocus()

        # FONT (Safely registered via resource_path)
        font_id = QFontDatabase.addApplicationFont(resource_path("assets/MinecraftRegular-Bmg3.otf"))
        if font_id != -1:
            font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
            self.font = QFont(font_family, 20)
            self.textBox.setFont(self.font)

        # PREVIOUS PAGE BUTTON (Mounted directly to 'self' with fixed paths)
        self.previousPageButton = QPushButton(self)
        self.previousPageButton.setObjectName("previousPageButton")
        self.previousPageButton.setStyleSheet("background: transparent; border: none; padding: 0;")
        prevPixmap = QPixmap(resource_path("assets/backward-arrow.png"))
        prevPixmap = prevPixmap.scaled(60, 60, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.previousPageButton.setIcon(QIcon(prevPixmap))
        self.previousPageButton.setIconSize(QSize(60, 60))
        self.previousPageButton.setFixedSize(60, 60)
        self.previousPageButton.move(40, self.height() - 85)
        self.previousPageButton.clicked.connect(self.previousPage)

        # NEXT PAGE BUTTON (Mounted directly to 'self' with fixed paths)
        self.nextPageButton = QPushButton(self)
        self.nextPageButton.setObjectName("nextPageButton")
        self.nextPageButton.setStyleSheet("background: transparent; border: none; padding: 0;")
        nextPixmap = QPixmap(resource_path("assets/forward-arrow.png"))
        nextPixmap = nextPixmap.scaled(60, 60, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.nextPageButton.setIcon(QIcon(nextPixmap))
        self.nextPageButton.setIconSize(QSize(60, 60))
        self.nextPageButton.setFixedSize(60, 60)
        self.nextPageButton.move(self.width() - 100, self.height() - 85)
        self.nextPageButton.clicked.connect(self.nextPage)

        # Show/hide rules based on current page state
        self.nextPageButton.show()
        if page == 1:
            self.previousPageButton.hide()
        else:
            self.previousPageButton.show()

        self.show()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_start_position = event.position().toPoint()

    def mouseMoveEvent(self, event):
        if event.buttons() == Qt.MouseButton.LeftButton:
            self.move(self.pos() + event.position().toPoint() - self.drag_start_position)

    def textControl(self):
        global page, data
        text = self.textBox.toPlainText()

        doc = self.textBox.document()
        box_height = self.textBox.height()

        if doc.size().height() > box_height:
            self.textBox.blockSignals(True)
            cursor = self.textBox.textCursor()
            pos = cursor.position()

            lo, hi = 0, len(text)
            while lo < hi - 1:
                mid = (lo + hi) // 2
                self.textBox.setPlainText(text[:mid])
                if self.textBox.document().size().height() <= box_height:
                    lo = mid
                else:
                    hi = mid

            self.textBox.setPlainText(text[:lo])
            cursor.setPosition(min(pos - 1, lo))
            self.textBox.setTextCursor(cursor)
            self.textBox.blockSignals(False)
            text = text[:lo]

        data[page - 1]["text"] = text
        with open("data.json", "w") as f:
            json.dump(data, f)

    def nextPage(self):
        global page, data
        page += 1

        if page > len(data):
            new_page = {"text": "", "page": page}
            data.append(new_page)
            with open("data.json", "w") as f:
                json.dump(data, f)

        if page <= len(data):
            self.textBox.setPlainText(data[page - 1]["text"])

        self.previousPageButton.show()

    def previousPage(self):
        global page, data
        if page > 1:
            page -= 1
            self.textBox.setPlainText(data[page - 1]["text"])

        if page == 1:
            self.previousPageButton.hide()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            QApplication.quit()
        else:
            super().keyPressEvent(event)

    def paintEvent(self, event):
        # Forcefully clears the window background rect before widgets draw over it
        painter = QPainter(self)
        painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Source)
        painter.fillRect(self.rect(), QColor(0, 0, 0, 0))
        super().paintEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    sys.exit(app.exec())