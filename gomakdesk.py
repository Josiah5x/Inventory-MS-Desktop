import sys
import num2words
import sqlite3
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon
from PyQt5.QtWidgets import (
    QApplication,
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QTextEdit, QHBoxLayout, QVBoxLayout,
    QGridLayout, QFrame, QTableWidget, QTableWidgetItem,
    QHeaderView, QTabWidget,QCalendarWidget,QWidget,QLabel,QPushButton,
    QVBoxLayout,QHBoxLayout,QGridLayout,QDialog,QFrame,QMessageBox,QCompleter,QFormLayout
)

class PurchaseInvoiceUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Purchase Invoice")
        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()
        # self.resize(1520, 950)
        self.setMinimumSize(1600, 850)
        # self.setGeometry(0, 0, 100, 400)

        self.setStyleSheet("""
            QWidget{
                background:#f3f3f3;
                font-family: Roboto;
                font-size:15px;
            }

            QLabel{
                color:#111;
                font-weight:300;
            }

            QLineEdit,QComboBox,QTextEdit{
                background:#ffffff;
                border:1px solid #cfcfcf;
                border-radius:6px;
                padding:12px;
                color:#333;
                font-size:15px;
            }

            QLineEdit:focus,QComboBox:focus,QTextEdit:focus{
                border:2px solid #2d7dd2;
            }

            QPushButton{
                background:#2d7dd2;
                color:white;
                border:none;
                border-radius:6px;
                padding:12px 18px;
                font-size:15px;
                font-weight:300;
            }

            QPushButton:hover{
                background:#1f6dc0;
            }

            QTableWidget:hover{
                background:#EDF5F0;
                border:1px solid #ddd;
                gridline-color:#e5e5e5;
                font-size:13px;
                padding: 15px;
            }

            QHeaderView::section{
                background:#ffffff;
                padding:12px;
                border:none;
                border-bottom:2px solid #e0e0e0;
                font-weight:300;
                color:#222;
                font-size:15px;
            }

            QTabBar::tab{
                background:#d9d9d9;
                padding:12px 30px;
                font-size:15px;
                font-weight:300;
                border-top-left-radius:5px;
                border-top-right-radius:5px;
                margin-right:2px;
            }

            QTabBar::tab:selected{
                background:#2d7dd2;
                color:white;
            }
        """)

        self.build_ui()

    def build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ================= TOP BLUE BAR =================
        top_bar = QFrame()
        top_bar.setFixedHeight(50)
        top_bar.setStyleSheet("background:orange;")

        top_layout = QHBoxLayout(top_bar)
        top_layout.setContentsMargins(20, 10, 20, 10)

        menu = QLabel("☰")
        menu.setStyleSheet("color:white;font-size:15px;font-weight:bold;")

        title = QLabel("PURCHASE INVOICES")
        title.setStyleSheet("""
            color:white;
            font-size:15px;
            font-weight:300;
        """)

        user = QLabel("JOSIAH. agvision.")
        user.setStyleSheet("""
            color:white;
            font-size:15px;
            font-weight:300;
        """)

        top_layout.addWidget(menu)
        top_layout.addSpacing(10)
        top_layout.addWidget(title)
        top_layout.addStretch()
        top_layout.addWidget(user)

        # ================= ACTION BAR =================
        action_bar = QFrame()
        action_bar.setFixedHeight(60)
        action_bar.setStyleSheet("background:#575757;")

        action_layout = QHBoxLayout(action_bar)
        action_layout.setContentsMargins(15, 15, 15, 15)
        action_layout.setSpacing(15)

        new_btn = QPushButton("➕ New")
        new_btn.setFixedHeight(45)
        new_btn.setStyleSheet("""
            QPushButton{
                background:#55b84d;
                color:white;
                font-size:15px;
                font-weight:300;
                border-radius:6px;
                padding:12px 20px;
            }
            QPushButton:hover{
                background:#4ca644;
            }
        """)
        save_btn = QPushButton("Save")
        save_btn.setFixedHeight(45)
        save_btn.setStyleSheet("""
            QPushButton{
                background:#19B2FF;
                color:white;
                font-size:15px;
                font-weight:300;
                border-radius:6px;
                padding:12px 20px;
            }
            QPushButton:hover{
                background:#4ca644;
            }
        """)

        print_btn = QPushButton("🖨 Print")
        refresh_btn = QPushButton("⟳")
        search_btn = QPushButton("⌕")

        invoice_info = QLabel("ISHIAQ STORE  11/05/2026 15:34")
        invoice_info.setStyleSheet("""
            color:white;
            font-size:15px;
            font-weight:300;
        """)

        for b in [print_btn, refresh_btn, search_btn]:
            b.setFixedHeight(45)

        action_layout.addWidget(new_btn)
        action_layout.addWidget(save_btn)
        action_layout.addWidget(print_btn)
        action_layout.addSpacing(25)
        action_layout.addWidget(refresh_btn)
        action_layout.addWidget(search_btn)
        action_layout.addSpacing(20)
        action_layout.addWidget(invoice_info)
        action_layout.addStretch()

        # ================= TABS =================
        tabs = QTabWidget()
        tabs.setDocumentMode(True)

        invoice_tab = QWidget()
        additional_tab = QWidget()

        tabs.addTab(invoice_tab, "Invoice")
        tabs.addTab(additional_tab, "Additional Info")

        # ================= MAIN CONTENT =================
        content_layout = QVBoxLayout(invoice_tab)
        content_layout.setContentsMargins(20, 20, 20, 20)

        self.top_content = QHBoxLayout()
        self.top_content.setSpacing(30)

        # ================= LEFT FORM =================
        left_form = QFrame()
        left_layout = QGridLayout(left_form)
        left_layout.setContentsMargins(0,0,150,0)
        left_layout.setVerticalSpacing(2)
        left_layout.setHorizontalSpacing(2)

        row = 0

        # Invoice
        left_layout.addWidget(QLabel("Invoice"), row, 0)

        self.purchase_code = QLineEdit("PU")
        self.purchase_year = QLineEdit("2026")
        self.purchase_number = QLineEdit("1422")

        self.purchase_code.setFixedHeight(42)
        self.purchase_year.setFixedHeight(42)
        self.purchase_number.setFixedHeight(42)
        # 
        # self.purchase_year.setFixedWidth(100)
        # self.purchase_code.setFixedWidth(100)
        # self.purchase_number.setFixedWidth(100)

        invoice_box = QHBoxLayout()
        invoice_box.addWidget(self.purchase_code)
        invoice_box.addWidget(self.purchase_year)
        invoice_box.addWidget(self.purchase_number)
        invoice_box.setContentsMargins(0,0,345,0)
        invoice_box.setStretch(0,0)

        invoice_widget = QWidget()
        invoice_widget.setLayout(invoice_box)

        left_layout.addWidget(invoice_widget, row, 1)

        # Supplier Invoice
        left_layout.addWidget(QLabel("Supplier Invoice"), row, 2)

        self.supplier_invoice = QLineEdit("#0129")
        self.supplier_invoice.setFixedHeight(42)
        self.supplier_invoice.setFixedWidth(345)

        left_layout.addWidget(self.supplier_invoice, row, 3)

        row += 1

        # Date
        left_layout.addWidget(QLabel("Date *"), row, 0)

        # date_edit = QLineEdit("11/05/2026")
        self.doc_date = DateLineEdit()
        self.doc_date.setFixedHeight(42)
        self.doc_date.setFixedWidth(380)

        left_layout.addWidget(self.doc_date, row, 1)

        # Currency
        left_layout.addWidget(QLabel("Currency *"), row, 2)

        self.currency = QComboBox()
        self.currency.addItems(["NGN", "USD", "EUR"])
        self.currency.setFixedHeight(42)
        self.currency.setFixedWidth(350)

        left_layout.addWidget(self.currency, row, 3)

        row += 1

        # Supplier
        left_layout.addWidget(QLabel("Supplier *"), row, 0)

        self.supplier = QComboBox()
        self.supplier.addItem("CEEJAY")
        self.supplier.setFixedHeight(42)
        self.supplier.setFixedWidth(380)

        left_layout.addWidget(self.supplier, row, 1)

        # Credit Facility
        left_layout.addWidget(QLabel("Credit Facility *"), row, 2)

        self.credits_fercility = QComboBox()
        self.credits_fercility.addItems(["CREDIT", "CASH"])
        self.credits_fercility.setFixedHeight(42)
        self.credits_fercility.setFixedWidth(350)

        left_layout.addWidget(self.credits_fercility, row, 3)

        row += 1

        # Address
        left_layout.addWidget(QLabel("Address *"), row, 0)

        self.address = QTextEdit()
        self.address.setText("ABUJA")
        self.address.setFixedHeight(90)
        self.address.setFixedWidth(380)

        left_layout.addWidget(self.address, row, 1)

        row += 1

        # Project
        left_layout.addWidget(QLabel("Project"), row, 0)

        self.project = QLineEdit()
        self.project.setFixedHeight(42)
        self.project.setFixedWidth(380)

        left_layout.addWidget(self.project, row, 1)

        # ================= SUMMARY PANEL =================
        summary = QFrame()
        summary.setStyleSheet("""
            QFrame{
                background:#dfeaf4;
                border-radius:10px;
            }
        """)

        self.summary_layout = QVBoxLayout(summary)
        self.summary_layout.setContentsMargins(0, 0, 50, 0)

        self.amount_top = QLabel("Amount                              42,000.00")
        self.amount_top.setStyleSheet("""
            font-size:15px;
            font-weight:600;
            background:transparent;
        """)

        self.discount_label = QLabel("Discount")
        self.discount_label.setStyleSheet("""
            font-size:15px;
            font-weight:600;
            background:transparent;
        """)

        self.discount_input = QLineEdit("0.00")
        self.discount_input.setFixedHeight(45)

        self.vat_label = QLabel("VAT")
        self.vat_label.setStyleSheet("""
            font-size:15px;
            font-weight:600;
            background:transparent;
        """)

        self.line = QFrame()
        self.line.setFrameShape(QFrame.HLine)
        self.line.setStyleSheet("background:#777;")

        self.ngn = QLabel("NGN")
        self.ngn.setStyleSheet("""
            font-size:15px;
            font-weight:600;
            color:black;
            background:transparent;
        """)

        self.total = QLabel("42,000.00")
        self.total.setAlignment(Qt.AlignRight)
        self.total.setStyleSheet("""
            font-size:15px;
            font-weight:600;
            color:#444;
            background:transparent;
        """)

        self.unpaid = QLabel("Unpaid 42,000.00")
        self.unpaid.setAlignment(Qt.AlignRight)
        self.unpaid.setStyleSheet("""
            font-size:15px;
            color:#2d7dd2;
            background:transparent;
        """)

        self.summary_layout.addWidget(self.amount_top)
        self.summary_layout.addSpacing(15)
        self.summary_layout.addWidget(self.discount_label)
        self.summary_layout.addWidget(self.discount_input)
        self.summary_layout.addSpacing(10)
        self.summary_layout.addWidget(self.vat_label)
        self.summary_layout.addSpacing(10)
        self.summary_layout.addWidget(self.line)
        self.summary_layout.addSpacing(20)
        self.summary_layout.addWidget(self.ngn)
        self.summary_layout.addWidget(self.total)
        self.summary_layout.addSpacing(20)
        self.summary_layout.addWidget(self.unpaid)

        self.top_content.addWidget(left_form, 3)
        self.top_content.addWidget(summary, 1)
        self.top_content.setSpacing(0)
        self.top_content.setContentsMargins(0,0,20,0)

        # ================= TABLE =================
        self.table = QTableWidget()
        self.table.setColumnCount(11)
        self.table.setColumnWidth(0, 10)
        self.table.setColumnWidth(1, 300)
        self.table.setColumnWidth(2, 120)
        self.table.setColumnWidth(4, 90)
        self.table.setHorizontalHeaderLabels([
            "","Product", "Description", "Warehouse",
            "Qty", "Unit", "Unit Price", "Amount",	"Disc%","Discount", "Gross Amount"
        ])


        # Optional: double click row to delete
        # self.table.doubleClicked.connect(self.remove_row)
        header_item = QTableWidgetItem("")
        header_item.setIcon(QIcon("icons/add_32x32.png"))
        self.table.setHorizontalHeaderItem(0, header_item)
        self.table.horizontalHeader().sectionClicked.connect(self.onHeader)

        self.table.itemChanged.connect(self.handle_item_change)

        # ===== PRODUCTS =====
        self.products = {
            "Rice": 500,
            "Beans": 400,
            "Garri": 300,
            "Sugar": 450
        }
        # ===== PRODUCTS =====
        self.units = {
            "1": "Pcs",
            "2": "Set",
            "3": "Ltr"
        }
        self.add_row()
        save_btn.clicked.connect(self.save_data)
        print(self.get_purchaseinvoice())

        # ================= ADD TO MAIN =================
        content_layout.addLayout(self.top_content)
        content_layout.addSpacing(10)
        content_layout.addWidget(self.table)

        main_layout.addWidget(top_bar)
        main_layout.addWidget(action_bar)
        main_layout.addWidget(tabs)
    # ===== SEARCHABLE DROPDOWN =====
    def create_combo(self):
        combo = QComboBox()
        combo.setEditable(True)

        items = list(self.units.values())
        combo.addItems(items)

        completer = QCompleter(items)
        completer.setCaseSensitivity(Qt.CaseInsensitive)
        completer.setFilterMode(Qt.MatchContains)

        combo.setCompleter(completer)
        return combo
    
    #======== Get data data ========
    def get_purchaseinvoice(self):
        self.cursor.execute("SELECT * FROM purchaseinvoice")
        return self.cursor.fetchall()
    #======== save data ========
    def add_purchaseinvoice(self, data):
        self.cursor.execute("""
        INSERT INTO purchaseinvoice(
            purchase_code, purchase_year, purchase_number, doc_date,
            supplier, address, project, currency, credit_facility
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)
        self.conn.commit()
        return self.cursor.lastrowid
    
    def save_data(self):
        puchaseinvoice_data = (
            self.purchase_code.text(),
            self.purchase_year.text(),
            self.purchase_number.text(),
            self.doc_date.text(),
            self.supplier.currentText(),
            self.address.toPlainText(),
            self.project.text(),
            self.currency.currentText(),
            self.credits_fercility.currentText()
        )
        print(puchaseinvoice_data)
        id = self.add_purchaseinvoice(puchaseinvoice_data)
        print("###",id)
        data = []
        # Iterate through each row
        for row in range(self.table.rowCount()):
            row_data = []
            # Iterate through each column in that row
            for column in range(self.table.columnCount()):
                item = self.table.item(row, column)
                # Check if the item exists (it might be None if the cell is empty)
                if item is not None:
                    row_data.append(item.text())
                else:
                    row_data.append("")  # Handle empty cells
            data.append(row_data)
        for i in range(len(data)):
            print(f"{data[i][2]} {self.purchase_number.text()} {id}")

    # ===== ADD ROW =====
    def add_row(self):
        row = self.table.rowCount()
        self.table.insertRow(row)

        combo = self.create_combo()
        self.table.setCellWidget(row, 4, combo)

        # 🔍 QLineEdit with dropdown
        self.line = QLineEdit()
        self.line.setPlaceholderText("Search product...")

        items = list(self.products.keys())
        completer = QCompleter(items)
        completer.setCaseSensitivity(Qt.CaseInsensitive)
        completer.setFilterMode(Qt.MatchContains)

        self.line.setCompleter(completer)

        # Show dropdown while typing
        self.line.textEdited.connect(lambda: completer.complete())

        # When selected
        self.line.editingFinished.connect(
            lambda r=row, le=self.line: self.product_selected(r, le.text())
        )

        self.table.setCellWidget(row, 1, self.line)



        # Default values
        for col in [3, 5, 7]:
            item = QTableWidgetItem("0")
            item.setTextAlignment(Qt.AlignRight)
            self.table.setItem(row, col, item)

        # Read-only calculated fields
        for col in [6, 8, 9]:
            item = QTableWidgetItem("")
            item.setFlags(Qt.ItemIsEnabled)
            self.table.setItem(row, col, item)
        for col in [6, 8, 9]:
            item = QTableWidgetItem("")
            item.setFlags(Qt.ItemIsEnabled)
            # self.table.horizontalHeader().setSectionsClickable(False)
            self.table.setItem(row, col, item)
    def onHeader(self, index):
        if index == 0:
            self.add_row()

    # ===== HANDLE CHANGE (FIXED) =====
    def handle_item_change(self, item):
        row = item.row()
        col = item.column()

        product = self.get_value(row, 0)

        if not product:
            return

        if col in [0, 3, 5, 6, 8, 9]:
            self.calculate_row(row)
            # print("Hiiii")
        

    # ===== PRODUCT SELECT =====
    def product_selected(self, row, name):
        if name not in self.products:
            return
        price = self.products[name]

        self.table.blockSignals(True)
        self.table.setItem(row, 5, QTableWidgetItem(str(price)))
        self.table.blockSignals(False)

        self.calculate_row(row)
    # ===== CALCULATE =====
    def calculate_row(self, row):
        try:
            qty = float(self.get_value(row, 3))
            price = float(self.get_value(row, 5))
            disc = float(self.get_value(row, 7))

            amount = qty * price
            discount = (disc / 100) * amount
            gross = amount - discount

            self.table.blockSignals(True)

            self.table.setItem(row, 6, QTableWidgetItem(f"{amount:,.2f}"))
            self.table.setItem(row, 8, QTableWidgetItem(f"{discount:,.2f}"))
            self.table.setItem(row, 9, QTableWidgetItem(f"{gross:,.2f}"))

            self.table.blockSignals(False)

            self.update_total()

        except:
            pass

    # ===== TOTAL =====
    def update_total(self):
        self.total = 0
        naira_words_conv = 0
        for row in range(self.table.rowCount()):
            try:
                clean_val = self.get_value(row, 9).replace(",", "")
                self.total += float(clean_val)
            except:
                pass

        self.total_label.setText(f"Total: {self.total:,.2f}")

    # ===== GET VALUE =====
    def get_value(self, row, col):
        widget = self.table.cellWidget(row, col)
        if widget:
            return widget.text()

        item = self.table.item(row, col)
        return item.text() if item else "0"
    # =================  AMOUNT TO NAIRA FUNCTION =================
    def ngn_to_words(self, amount):
        # Split naira and kobo
        naira = int(amount)
        kobo = int(round((amount - naira) * 100))
        
        naira_words = num2words(naira)
        
        if kobo > 0:
            kobo_words = num2words(kobo)
            return f"{naira_words.capitalize()} Naira and {kobo_words} Kobo".replace(" and", ",")
        else:
            return f"{naira_words.capitalize()} Naira"
    # ================= REMOVE ROW FUNCTION =================
    def remove_row(self):
        row = self.table.currentRow()
        if row >= 0:
            self.table.removeRow(row)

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
        self.product_code = QLineEdit()
        self.product_name = QLineEdit()
        self.secondary_name = QLineEdit()

        self.description = QTextEdit()

        self.type_combo = QComboBox()
        self.type_combo.addItems(["Stock"])

        self.vat_combo = QComboBox()
        self.vat_combo.addItems(["VAT"])

        self.unit_combo = QComboBox()
        self.unit_combo.addItems(["Pcs"])

        self.price_edit = QLineEdit()

        self.currency_combo = QComboBox()
        self.currency_combo.addItems(["--None--", "NGN", "USD"])


        # Unit Layout
        unit_layout = QHBoxLayout()

        self.add_btn = QPushButton("+")
        self.add_btn.setFixedSize(35, 35)

        self.add_btn.setStyleSheet("""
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
        self.save_product_btn = QPushButton("Save")
        self.save_product_btn.setFixedSize(80, 35)

        self.save_product_btn.setStyleSheet("""
            QPushButton {
                background: #15c315;
                border-radius: 8px;
                color: white;
                font-size: 20px;
                font-weight: bold;
            }

            QPushButton:hover {
                background: #0ea80e;
            }
        """)
        
        

        unit_layout.addWidget(self.unit_combo)
        unit_layout.addWidget(self.add_btn)

        unit_widget = QWidget()
        unit_widget.setLayout(unit_layout)
        #====== Get Product forms Value ======
        def saveProduct():
            self.product_Object = (
                self.product_code.text(),
                self.product_name.text(),
                self.secondary_name.text(),
                self.description.toPlainText(),
                self.type_combo.currentText(),
                self.vat_combo.currentText(),
                self.unit_combo.currentText(),
                self.price_edit.text(),
                self.currency_combo.currentText()
            )
            print(self.product_Object)
        #====== Save Product ======
        

        # Labels
        def make_label(text):
            lbl = QLabel(text)
            lbl.setFont(font)
            return lbl
        

        form_layout.addRow(make_label("Product Code *"), self.product_code)
        form_layout.addRow(make_label("Product Name *"), self.product_name)
        form_layout.addRow(make_label("Secondary Name"), self.secondary_name)
        form_layout.addRow(make_label("Description"), self.description)
        form_layout.addRow(make_label("Type *"), self.type_combo)
        form_layout.addRow(make_label("VAT Category *"), self.vat_combo)
        form_layout.addRow(make_label("Unit *"), unit_widget)
        form_layout.addRow(make_label("Selling Price"), self.price_edit)
        form_layout.addRow(make_label("Currency"), self.currency_combo)
        form_layout.addRow(make_label(""), self.save_product_btn)

        #========functiond connection==========
        self.save_product_btn.clicked.connect(saveProduct)
        # Add form to main tab
        self.main_tab.setLayout(form_layout)


class CalendarPopup(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowFlags(Qt.Popup)
        self.setFixedSize(300, 250)

        layout = QVBoxLayout(self)

        self.calendar = QCalendarWidget()
        self.calendar.setGridVisible(True)

        layout.addWidget(self.calendar)


class DateLineEdit(QLineEdit):
    def __init__(self):
        super().__init__()

        self.setPlaceholderText("Click to select date")
        self.calendar_popup = CalendarPopup(self)

        # Select date from calendar
        self.calendar_popup.calendar.clicked.connect(self.set_date)

    def mousePressEvent(self, event):
        super().mousePressEvent(event)

        # Position popup below QLineEdit
        pos = self.mapToGlobal(self.rect().bottomLeft())
        self.calendar_popup.move(pos)

        # Show popup
        self.calendar_popup.show()

    def set_date(self, date):
        self.setText(date.toString("dd/MM/yyyy"))
        self.calendar_popup.hide()


class ModuleButton(QPushButton):
    def __init__(self, icon, text):
        super().__init__()

        self.module_name = text.replace("\n", " ")

        self.setFixedSize(220, 170)
        self.setCursor(Qt.PointingHandCursor)

        self.setStyleSheet("""
            QPushButton{
                background: transparent;
                border:none;
                border-radius:15px;
            }

            QPushButton:hover{
                background: rgba(45,125,210,0.08);
            }

            QPushButton:pressed{
                background: rgba(45,125,210,0.15);
            }
        """)

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(12)

        # ================= ICON =================
        icon_circle = QLabel(icon)
        icon_circle.setAlignment(Qt.AlignCenter)
        icon_circle.setFixedSize(74, 74)

        icon_circle.setStyleSheet("""
            QLabel{
                background:white;
                border:1px solid #d6d6d6;
                border-radius:37px;
                color:#2d7dd2;
                font-size:15px;
                font-weight:300;
            }
        """)

        # ================= TEXT =================
        label = QLabel(text)
        label.setAlignment(Qt.AlignCenter)

        label.setStyleSheet("""
            QLabel{
                color:#111;
                font-size:15px;
                font-weight:300;
            }
        """)

        layout.addWidget(icon_circle, alignment=Qt.AlignCenter)
        layout.addWidget(label)

        # ================= CLICK EVENT =================
        self.clicked.connect(self.open_module)

    # =====================================================
    # BUTTON CLICK FUNCTION
    # =====================================================
    def open_module(self):
        if self.module_name == "Purchases":
            self.purchase_window = PurchaseInvoiceUI()
            self.purchase_window.show()
        elif self.module_name == "Product":
            self.product_window = ProductFormUI()
            self.product_window.show()
        else:
            QMessageBox.information(
            self,
            "Module Opened",
            "Not Found")

        # Example:
        # if self.module_name == "Accounting":
        #     self.accounting_window = AccountingWindow()
        #     self.accounting_window.show()



class DashboardUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Wizard Cloud Dashboard")
        # self.resize(1920, 1000)
        self.setGeometry(50, 50, 1800, 700)
        # self.setMinimumSize(1400, 850)
        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()

        self.setStyleSheet("""
            QWidget{
                background:#f4f4f4;
                font-family: Segoe UI;
            }
        """)

        self.build_ui()

    def build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # =====================================================
        # TOP NAVBAR
        # =====================================================
        top_bar = QFrame()
        top_bar.setFixedHeight(58)
        top_bar2 = QFrame()
        top_bar2.setFixedHeight(58)

        top_bar.setStyleSheet("""
            QFrame{
                background:orange;
            }
        """)
        top_bar2.setStyleSheet("""
            QFrame{
                background:#333;
            }
        """)

        top_layout = QHBoxLayout(top_bar)
        top_layout.setContentsMargins(18, 0, 18, 0)
        top_layout.setSpacing(18)

        # ================= MENU =================
        menu = QLabel("☰")
        menu.setStyleSheet("""
            color:white;
            font-size:15px;
            font-weight:300;
        """)

        # ================= LOGO =================
        logo = QLabel("WIZARD\nCLOUD")
        logo.setAlignment(Qt.AlignCenter)

        logo.setStyleSheet("""
            color:white;
            font-size:15px;
            font-weight:300;
        """)

        # ================= USER =================
        user = QLabel("JOSIAH. agvision.")
        user.setStyleSheet("""
            color:white;
            font-size:15px;
            font-weight:300;
        """)

        # =====================================================
        # TOP ICON BUTTONS
        # =====================================================
        def top_icon(text):
            btn = QPushButton(text)
            btn.setFixedSize(38, 38)

            btn.setStyleSheet("""
                QPushButton{
                    background:#1668c8;
                    border:none;
                    border-radius:19px;
                    color:white;
                    font-size:15px;
                    font-weight:300;
                }

                QPushButton:hover{
                    background:#0f5bb7;
                }
            """)

            return btn

        cart = top_icon("🛒")
        bell = top_icon("🔔")
        like = top_icon("👍")
        lang = top_icon("En")
        plus = top_icon("➕")
        profile = top_icon("👤")

        # ================= TOP BUTTON CLICKS =================
        cart.clicked.connect(lambda: self.top_clicked("Cart"))
        bell.clicked.connect(lambda: self.top_clicked("Notifications"))
        like.clicked.connect(lambda: self.top_clicked("Likes"))
        lang.clicked.connect(lambda: self.top_clicked("Language"))
        plus.clicked.connect(lambda: self.top_clicked("Add"))
        profile.clicked.connect(lambda: self.top_clicked("Profile"))

        top_layout.addWidget(menu)
        top_layout.addStretch(1)

        top_layout.addWidget(logo)

        top_layout.addStretch(2)

        top_layout.addWidget(user)
        top_layout.addSpacing(20)

        top_layout.addWidget(cart)
        top_layout.addWidget(bell)
        top_layout.addWidget(like)
        top_layout.addWidget(lang)
        top_layout.addWidget(plus)
        top_layout.addWidget(profile)

        # =====================================================
        # BODY
        # =====================================================
        body = QWidget()

        body_layout = QVBoxLayout(body)
        body_layout.setAlignment(Qt.AlignTop | Qt.AlignHCenter)

        grid = QGridLayout()
        grid.setHorizontalSpacing(70)
        grid.setVerticalSpacing(42)

        modules = [
            ("🧮", "Accounting"),
            ("👨‍💼", "Product"),
            ("📈", "Sales"),

            ("🏦", "Banking"),
            ("🛒", "Purchases"),
            ("🧾", "Reports"),

            ("💰", "Fixed Assets"),
            ("🏠", "Warehouse\nManagement"),
            ("👨‍💼", "Payroll Nigeria"),

            ("📋", "Project"),
        ]

        row = 0
        col = 0

        for icon, name in modules:
            card = ModuleButton(icon, name)

            grid.addWidget(card, row, col)

            col += 1

            if col > 2:
                col = 0
                row += 1

        body_layout.addSpacing(42)
        body_layout.addLayout(grid)
        body_layout.addStretch()

        # =====================================================
        # MAIN
        # =====================================================
        main_layout.addWidget(top_bar)
        main_layout.addWidget(top_bar2)
        main_layout.addWidget(body)

    # =====================================================
    # TOP ICON CLICK
    # =====================================================
    def top_clicked(self, name):
        QMessageBox.information(
            self,
            "Top Menu",
            f"{name} Clicked"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    app.setFont(QFont("Roboto", 13))
    app.setStyle('Fusion') 
    window = ProductFormUI()
    window.showMaximized()


    sys.exit(app.exec_())