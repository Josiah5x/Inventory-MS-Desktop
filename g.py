import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QFrame,
    QTabWidget, QTextEdit
)


# ==========================
# TAB 1
# ==========================
class InvoicePage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Invoice Page"))
        layout.addWidget(QTextEdit())


# ==========================
# TAB 2
# ==========================
class ScanPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Scan Page"))
        layout.addWidget(QTextEdit())


# ==========================
# TAB 3
# ==========================
class PreviewPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Preview Page"))
        layout.addWidget(QTextEdit())


# ==========================
# TAB 4
# ==========================
class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Settings Page"))
        layout.addWidget(QTextEdit())



# ==========================
# MAIN WINDOW
# ==========================
class ScannerUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Scanner UI")
        self.resize(1200, 700)

        # Stores already-opened tabs
        self.open_tabs = {}
        main_layout = QHBoxLayout(self)

        # ==========================
        # LEFT PANEL
        # ==========================
        left_panel = QFrame()
        left_panel.setFixedWidth(250)
        left_panel.setStyleSheet("""
            QFrame{
                background:#1e1e1e;
            }
            QPushButton{
                background:#4CAF50;
                color:white;
                padding:10px;
                border:none;
                border-radius:5px;
                font-weight:bold;
            }
            QPushButton:hover{
                background:#45a049;
            }
        """)

        left_layout = QVBoxLayout(left_panel)

        btn_invoice = QPushButton("Invoice")
        btn_scan = QPushButton("Scan")
        btn_preview = QPushButton("Preview")
        btn_settings = QPushButton("Settings")

        left_layout.addWidget(btn_invoice)
        left_layout.addWidget(btn_scan)
        left_layout.addWidget(btn_preview)
        left_layout.addWidget(btn_settings)
        left_layout.addStretch()

        # ==========================
        # RIGHT PANEL
        # ==========================
        right_layout = QVBoxLayout()

        top_bar = QHBoxLayout()

        pages_label = QLabel("All Pages 0 / 1 Selected")

        save_btn = QPushButton("Save")
        save_btn.setStyleSheet("""
            QPushButton{
                background:#2196F3;
                color:white;
                padding:8px 15px;
                border:none;
                border-radius:5px;
            }
        """)

        top_bar.addWidget(pages_label)
        top_bar.addStretch()
        top_bar.addWidget(save_btn)

        # ==========================
        # TAB WIDGET
        # ==========================
        self.tabs = QTabWidget()

        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)

        self.tabs.setStyleSheet("""
            QTabBar::tab{
                background:#dddddd;
                padding:10px;
                min-width:120px;
            }

            QTabBar::tab:selected{
                background:#2196F3;
                color:white;
            }

            QTabWidget::pane{
                border:1px solid #cccccc;
                background:white;
            }
        """)

        # Add pages
        # self.tabs.addTab(InvoicePage(), "Invoice")
        # self.tabs.addTab(ScanPage(), "Scan")
        # self.tabs.addTab(PreviewPage(), "Preview")
        # self.tabs.addTab(SettingsPage(), "Settings")
         # Fixed Invoice Tab
        self.invoice_page = InvoicePage()
        self.tabs.addTab(self.invoice_page, "Invoice")

        # Menu buttons switch tabs
        # btn_invoice.clicked.connect(lambda: self.open_tab("Invoice",InvoicePage))
        btn_scan.clicked.connect(lambda: self.tabs.setCurrentIndex(1))
        btn_preview.clicked.connect(lambda: self.tabs.setCurrentIndex(2))
        btn_settings.clicked.connect(lambda: self.tabs.setCurrentIndex(3))

        right_layout.addLayout(top_bar)
        right_layout.addWidget(self.tabs)

        # ==========================
        # ADD TO MAIN WINDOW
        # ==========================
        main_layout.addWidget(left_panel)
        main_layout.addLayout(right_layout)

    def open_tab(self, title, page_class):

        # If already opened, switch to it
        if title in self.open_tabs:
            self.tabs.setCurrentWidget(
                self.open_tabs[title]
            )
            return

        # Create new page
        page = page_class()

        # Add tab
        self.tabs.addTab(page, title)
        self.tabs.setCurrentWidget(page)

        # Save reference
        self.open_tabs[title] = page


    def close_tab(self, index):

        widget = self.tabs.widget(index)

        # Prevent Invoice tab from closing
        if widget == self.invoice_page:
            return

        title = self.tabs.tabText(index)

        self.tabs.removeTab(index)

        if title in self.open_tabs:
            del self.open_tabs[title]

        widget.deleteLater()


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = ScannerUI()
    window.show()

    sys.exit(app.exec_())