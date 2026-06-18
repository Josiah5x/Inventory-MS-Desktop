import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QTabWidget
)


class BrowserTabs(QTabWidget):
    def __init__(self):
        super().__init__()

        self.setDocumentMode(True)
        self.setMovable(True)
        self.setTabsClosable(True)
        self.tabCloseRequested.connect(self.close_tab)

        # Add (+) button aligned with tabs
        self.btn_add = QPushButton("+")
        self.btn_add.setFixedSize(28, 28)
        self.btn_add.clicked.connect(self.create_new_tab)

        self.setCornerWidget(self.btn_add, Qt.TopRightCorner)

        self.setStyleSheet("""
            QTabWidget {
                border: none;
                margin: 0px;
                padding: 0px;
                background: #202124;
            }

            QTabWidget::pane {
                border: none;
                margin: 0px;
                padding: 0px;
                background: #202124;
            }

            QTabBar::tab {
                background: #2d2d30;
                color: white;
                height: 34px;
                min-width: 130px;
                padding: 5px 15px;
                margin-right: 1px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
            }

            QTabBar::tab:selected {
                background: #0078D7;
            }

            QTabBar::tab:hover {
                background: #3b3b3b;
            }

            QPushButton {
                background: transparent;
                color: white;
                border: none;
                font-size: 20px;
                font-weight: bold;
            }

            QPushButton:hover {
                background: #3a3a3a;
                border-radius: 4px;
            }

            QWidget {
                background: #202124;
                color: white;
            }
        """)

        # Default tabs
        self.add_tab("Dashboard")
        self.add_tab("Products")
        self.add_tab("Customers")

    def add_tab(self, title):
        page = QWidget()

        layout = QVBoxLayout(page)
        layout.setContentsMargins(20, 20, 20, 20)

        label = QLabel(title)
        label.setAlignment(Qt.AlignCenter)
        label.setFont(QFont("Segoe UI", 20))

        layout.addWidget(label)

        self.addTab(page, title)

    def create_new_tab(self):
        count = self.count() + 1
        self.add_tab(f"Tab {count}")
        self.setCurrentIndex(self.count() - 1)

    def close_tab(self, index):
        if self.count() > 1:
            self.removeTab(index)


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Modern Browser Tabs")
        self.resize(1600, 900)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.tabs = BrowserTabs()
        layout.addWidget(self.tabs)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    app.setStyle("Fusion")

    window = MainWindow()
    window.showMaximized()

    sys.exit(app.exec_())