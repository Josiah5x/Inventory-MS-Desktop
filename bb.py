import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QTextEdit,
    QComboBox,
    QPushButton,
    QTabWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout
)


class ProductFormUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Product Form")
        self.resize(950, 650)

        self.setStyleSheet("""
            QWidget {
                background-color: #f5f5f5;
                font-family: Segoe UI;
                font-size: 14px;
            }

            QTabBar::tab {
                background: transparent;
                padding: 12px 24px;
                margin-right: 5px;
                border: none;
            }

            QTabBar::tab:selected {
                background: #4d8fcc;
                color: white;
                border-radius: 3px;
            }

            QLabel {
                font-weight: bold;
                color: #111;
            }

            QLineEdit,
            QTextEdit,
            QComboBox {
                background: white;
                border: 1px solid #d0d0d0;
                border-radius: 4px;
                padding: 8px;
            }

            QLineEdit {
                height: 20px;
            }

            QTextEdit {
                min-height: 100px;
            }

            QComboBox {
                height: 35px;
            }

            QPushButton {
                background: #4d8fcc;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 8px;
            }

            QPushButton:hover {
                background: #357abd;
            }
        """)

        self.build_ui()

    def build_ui(self):

        main_layout = QVBoxLayout(self)

        # =========================
        # TOP ROW
        # =========================
        top_layout = QHBoxLayout()

        self.tabs = QTabWidget()

        # Main Tab
        self.main_tab = QWidget()

        # Other Tabs
        self.tabs.addTab(self.main_tab, "Main Information")
        self.tabs.addTab(QWidget(), "Additional Info")
        self.tabs.addTab(QWidget(), "Additional Fields")
        self.tabs.addTab(QWidget(), "Related")

        top_layout.addWidget(self.tabs)

        # Active section
        active_layout = QHBoxLayout()

        active_label = QLabel("✔ Active")
        active_label.setStyleSheet("""
            color: green;
            font-size: 16px;
        """)

        edit_btn = QPushButton("✎")
        edit_btn.setFixedSize(35, 35)

        active_layout.addWidget(active_label)
        active_layout.addWidget(edit_btn)

        top_layout.addLayout(active_layout)

        main_layout.addLayout(top_layout)

        # =========================
        # FORM
        # =========================
        form_layout = QFormLayout()
        form_layout.setHorizontalSpacing(40)
        form_layout.setVerticalSpacing(15)

        font = QFont()
        font.setPointSize(11)
        font.setBold(True)

        # Widgets
        product_code = QLineEdit()
        product_name = QLineEdit()
        secondary_name = QLineEdit()

        description = QTextEdit()

        type_combo = QComboBox()
        type_combo.addItems(["Stock"])

        vat_combo = QComboBox()
        vat_combo.addItems(["--None--"])

        unit_combo = QComboBox()
        unit_combo.addItems(["--None--"])

        price_edit = QLineEdit()

        currency_combo = QComboBox()
        currency_combo.addItems(["--None--"])

        # Unit Layout
        unit_layout = QHBoxLayout()

        add_btn = QPushButton("+")
        add_btn.setFixedSize(35, 35)

        add_btn.setStyleSheet("""
            QPushButton {
                background: #15c315;
                border-radius: 17px;
                color: white;
                font-size: 20px;
                font-weight: bold;
            }

            QPushButton:hover {
                background: #0ea80e;
            }
        """)

        unit_layout.addWidget(unit_combo)
        unit_layout.addWidget(add_btn)

        unit_widget = QWidget()
        unit_widget.setLayout(unit_layout)

        # Labels
        def make_label(text):
            lbl = QLabel(text)
            lbl.setFont(font)
            return lbl

        form_layout.addRow(make_label("Product Code *"), product_code)
        form_layout.addRow(make_label("Product Name *"), product_name)
        form_layout.addRow(make_label("Secondary Name"), secondary_name)
        form_layout.addRow(make_label("Description"), description)
        form_layout.addRow(make_label("Type *"), type_combo)
        form_layout.addRow(make_label("VAT Category *"), vat_combo)
        form_layout.addRow(make_label("Unit *"), unit_widget)
        form_layout.addRow(make_label("Selling Price"), price_edit)
        form_layout.addRow(make_label("Currency"), currency_combo)

        # Add form to main tab
        self.main_tab.setLayout(form_layout)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = ProductFormUI()
    window.show()

    sys.exit(app.exec_())