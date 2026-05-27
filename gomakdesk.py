import sys
import num2words
import sqlite3
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon, QColor
from PyQt5.QtWidgets import (
    QApplication,
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QTextEdit, QHBoxLayout, QVBoxLayout,
    QGridLayout, QFrame, QTableWidget, QTableWidgetItem,
    QHeaderView, QTabWidget,QCalendarWidget,QWidget,QLabel,QPushButton,QSizePolicy,
    QVBoxLayout,QHBoxLayout,QGridLayout,QDialog,QFrame,QMessageBox,QCompleter,QFormLayout,QCheckBox
)

class PurchaseInvoiceUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Purchase Invoice")
        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()
        # self.resize(1520, 950)
        # self.setMinimumSize(1600, 850)
        # self.setGeometry(0, 0, 100, 400)
        screen = QApplication.primaryScreen().availableGeometry()

        width = int(screen.width() * 0.95)
        height = int(screen.height() * 0.95)

        self.resize(width, height)
        # self.setMinimumSize(1100, 700)
        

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

            QTableWidget{
                background:#003;
                border:1px solid #ddd;
                gridline-color:#e5e5e5;
                font-size:13px;
                padding: 15px;
                height:45px;
            }
            QTableWidget:hover{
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
                        background-color: #1e88e5;
                        color: white;
                        border: 1px solid #1976d2;
                        border-radius: 4px;
                        font-size: 16px;
                        font-family: Segoe UI;
                        padding: 8px 16px;
                    }

                    QPushButton:hover{
                        background-color: #2196f3;
                    }

                    QPushButton:pressed{
                        background-color: #1565c0;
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
        self.top_content.setSpacing(0)
        

        # ================= LEFT FORM =================
        left_form = QFrame()
        left_layout = QGridLayout(left_form)
        # left_layout.setVerticalSpacing(2)
        # left_layout.setHorizontalSpacing(2)
        left_layout.setContentsMargins(0,0,0,0)
        left_layout.setRowStretch(0,15)

       
        
        # --- Create Master Vertical Layout ---
        main_vbox = QVBoxLayout()
        main_vbox.setSpacing(5)  # Vertical spacing between rows
        main_vbox.setContentsMargins(0, 0, 0, 0)

        # 1. Invoice Row
        invoice_row = QHBoxLayout()
        invoice_label = QLabel("Invoice")
        invoice_label.setFixedWidth(80) # Lock label width so inputs line up perfectly
        
        self.purchase_code = QLineEdit("PU")
        self.purchase_year = QLineEdit("2026")
        self.purchase_number = QLineEdit("1422")

        self.purchase_code.setFixedHeight(35)
        self.purchase_year.setFixedHeight(35)
        self.purchase_number.setFixedHeight(35)
        
        self.purchase_code.setFixedWidth(60)
        self.purchase_year.setFixedWidth(80)
        self.purchase_number.setFixedWidth(234) # 380 total minus fields and 6px gaps

        invoice_sub_layout = QHBoxLayout()
        invoice_sub_layout.setSpacing(6)
        invoice_sub_layout.addWidget(self.purchase_code)
        invoice_sub_layout.addWidget(self.purchase_year)
        invoice_sub_layout.addWidget(self.purchase_number)

        invoice_row.addWidget(invoice_label)
        invoice_row.addLayout(invoice_sub_layout)
        invoice_row.addStretch(1) # Pushes everything smoothly to the left
        main_vbox.addLayout(invoice_row)

        # 2. Date Row
        date_row = QHBoxLayout()
        date_label = QLabel("Date *")
        date_label.setFixedWidth(80)
        
        self.doc_date = DateLineEdit()
        self.doc_date.setFixedHeight(35)
        self.doc_date.setFixedWidth(380)

        date_row.addWidget(date_label)
        date_row.addWidget(self.doc_date)
        date_row.addStretch(1)
        main_vbox.addLayout(date_row)

        # 3. Supplier Row
        supplier_row = QHBoxLayout()
        supplier_label = QLabel("Supplier *")
        supplier_label.setFixedWidth(80)
        
        self.supplier = QComboBox()
        self.supplier.setFixedHeight(35)
        self.supplier.setFixedWidth(380)

        supplier_row.addWidget(supplier_label)
        supplier_row.addWidget(self.supplier)
        supplier_row.addStretch(1)
        main_vbox.addLayout(supplier_row)

        # 4. Address Row
        address_row = QHBoxLayout()
        address_label = QLabel("Address *")
        address_label.setFixedWidth(80)
        
        self.address = QTextEdit()
        self.address.setText("--None--")
        self.address.setFixedHeight(90)
        self.address.setFixedWidth(380)

        address_row.addWidget(address_label)
        address_row.addWidget(self.address)
        address_row.addStretch(1)
        main_vbox.addLayout(address_row)

        # 5. Project Row
        project_row = QHBoxLayout()
        project_label = QLabel("Project")
        project_label.setFixedWidth(80)
        
        self.project = QLineEdit()
        self.project.setFixedHeight(35)
        self.project.setFixedWidth(380)

        project_row.addWidget(project_label)
        project_row.addWidget(self.project)
        project_row.addStretch(1)
        main_vbox.addLayout(project_row)
        
        # Apply the master vertical stack to your widget container
        # self.setLayout(main_vbox)
        lefts_widget = QWidget()
        lefts_widget.setLayout(main_vbox)

        left_layout.addWidget(lefts_widget, 0, 1)
        
#       ////////////////////////////////////////////////////////
        center_vbox = QVBoxLayout()
        center_vbox.setSpacing(30)  # Vertical spacing between rows
        center_vbox.setContentsMargins(0, 60, 0, 60)
        # Supplier Invoice
        supplier_invoice_row = QHBoxLayout()
        supplier_invoice_label =QLabel("Supplier Invoice")
        supplier_invoice_label.setFixedWidth(120)

        self.supplier_invoice = QLineEdit("#0129")
        self.supplier_invoice.setFixedHeight(35)
        self.supplier_invoice.setFixedWidth(245)

        supplier_invoice_row.addWidget(supplier_invoice_label)
        supplier_invoice_row.addWidget(self.supplier_invoice)
        supplier_invoice_row.addStretch(1)
        center_vbox.addLayout(supplier_invoice_row)


        # Currency
        currency_row = QHBoxLayout()
        currency_label = QLabel("Currency *")
        supplier_invoice_label.setFixedWidth(90)

        self.currency = QComboBox()
        non =["--None--"]
        self.currency.addItems(non+["NGN", "USD", "EUR"])
        self.currency.setFixedHeight(35)
        self.currency.setFixedWidth(245)

        currency_row.addWidget(currency_label)
        currency_row.addWidget(self.currency)
        currency_row.addStretch(1)
        center_vbox.addLayout(currency_row)


        # Credit Facility
        credits_fercility_row = QHBoxLayout()
        credits_fercility_label = QLabel("Credit Facility *")
        credits_fercility_label.setFixedWidth(90)
        non =["--None--"]
        self.credits_fercility = QComboBox()
        self.credits_fercility.addItems(non+["CREDIT", "CASH", "30 Days"])
        self.credits_fercility.setFixedHeight(35)
        self.credits_fercility.setFixedWidth(245)
        
        credits_fercility_row.addWidget(credits_fercility_label)
        credits_fercility_row.addWidget(self.credits_fercility)
        credits_fercility_row.addStretch(1)
        center_vbox.addLayout(credits_fercility_row)

        center_widget = QWidget()
        center_widget.setLayout(center_vbox)

        left_layout.addWidget(center_widget, 0, 2)

     

        # ================= SUMMARY PANEL =================
        summary = QFrame()
        summary.setStyleSheet("""
            QFrame{
                background:#dfeaf4;
                border-radius:10px;
            }
        """)

        self.summary_layout = QVBoxLayout(summary)
        self.summary_layout.setContentsMargins(0, 0, 0, 0)

        self.amount_top = QLabel("Amount 42,000.00")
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
        self.top_content.setContentsMargins(0,0,0,0)

        #================GETTING DATA FROM DATABASE===================
        def get_productId(self, product_name):
            self.cursor.execute(f"SELECT id,product_code,product_name  FROM products WHERE product_code = {product_name}")
            return self.cursor.fetchall()
        
        def get_Allproduct():
            self.cursor.execute("SELECT * FROM products")
            return self.cursor.fetchall()
        def get_AllSupplier():
            self.cursor.execute("SELECT * FROM supplier")
            return self.cursor.fetchall()

        def get_purchaseinvoiceId(self, supplier_name):
            self.cursor.execute(f"SELECT supplier_name  FROM products WHERE product_code = {supplier_name}")
            return self.cursor.fetchall()
        def get_Allpurchaseinvoice(self):
            self.cursor.execute("SELECT * FROM purchaseinvoice")
            return self.cursor.fetchall()

        # ================= TABLE =================
        self.table = QTableWidget()
        self.table.setColumnCount(11)
        self.table.setColumnWidth(0, 10)
        self.table.setColumnWidth(1, 300)
        self.table.setColumnWidth(2, 250)
        self.table.setColumnWidth(3, 120)
        self.table.setColumnWidth(4, 120)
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
        self.product_data = get_Allproduct()
        self.supplier_data = get_AllSupplier()
        # data =[row[1] for row in self.supplier_data]
        # non =["--None--"]
        # self.supplier.addItems(non+data)

        # Loop through the set of tuples
        for row in self.supplier_data:
            company_name = row[1]    # Index 0: 1, 2
            company_address = row[6]  # Index 1: 
            self.supplier.addItem(company_name, company_address)

        self.supplier.currentIndexChanged.connect(self.on_selection_changed)

        
            
        # print(data)
        # for row in self.data:
        #     print(f"{row[1]}{row[2]}")

        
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
        # print(self.get_purchaseinvoice())

        # ================= ADD TO MAIN =================
        content_layout.addLayout(self.top_content)
        content_layout.addSpacing(10)
        content_layout.addWidget(self.table)

        main_layout.addWidget(top_bar)
        main_layout.addWidget(action_bar)
        main_layout.addWidget(tabs)
    def on_selection_changed(self):
        # Prints the unique ID (e.g., 1 or 2)
        selected_id = self.supplier.currentData()
        self.address.setText(selected_id)
        # print(f"Selected Key/ID: {selected_id}")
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
    #======== Get data data ========
    def get_purchaseinvoiceitems(self):
        self.cursor.execute("SELECT * FROM purchaseinvoiceitems")
        return self.cursor.fetchall()
    #======== save data ========
    def add_purchaseinvoiceitems(self, data):
        self.cursor.execute("""
        INSERT INTO purchaseinvoiceitems (
        purchaseinvoice_id, product_id, description, warehouse, 
        quantity, unit, unit_price, discount_percentage, 
        vat_percentage, amount, discount, net_amount
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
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
        product_dict = {row[2]: f"{row[1]} - {row[2]}" for row in self.product_data}
        # print(product_dict)
        items = list(product_dict.values())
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
            self.table.setRowHeight(col,60)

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
            QTextEdit
             {
                background: white;
                border: 1px solid #d0d0d0;
                border-radius: 4px;
                padding: 8px;
            }
            QComboBox QAbstractItemView {
                selection-background-color: #3498db; /* Highlight Background */
                selection-color: #000;            /* Highlight Text Color */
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


        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()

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
        self.unit_combo.addItems(["PCS", "BOX", "PACK", "KG", "LITRE"])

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
        


        #====== save in database=======
        def add_purchaseinvoiceitems(self, data):
            self.cursor.execute("""
            INSERT INTO purchaseinvoiceitems(
                purchaseinvoice_id, product_id, description, warehouse,
                quantity, unit, unit_price, discount_percentage, vat_percentage,
                amount, discount, net_amount
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, data)

            self.conn.commit()
            return self.cursor.lastrowid
        def add_product(self, data):
            self.cursor.execute("""
            INSERT INTO products(
                product_code, product_name, secondary_name, description,
                type, vat_category, unit, selling_price, selling_currency
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, data)

            self.conn.commit()
            return self.cursor.lastrowid
        #====== Get Product forms Value ======
        def saveProduct():
            product_Object = (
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
            # print(product_Object)
            id = add_product(self, product_Object)
            print(id)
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

class SupplierForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Supplier Form")
        self.resize(1400, 650)
        self.setStyleSheet("background:#efefef;")
        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()
        self.build_ui()

    def build_ui(self):

        # ================= MAIN LAYOUT =================
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(15)

        # ======================================================
        # LEFT SIDE
        # ======================================================
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setSpacing(10)
        left_layout.setContentsMargins(0,0,50,0)

        # TOP BAR
        top_bar = QHBoxLayout()

        title = QLabel("Main Information")
        title.setFixedHeight(42)
        title.setStyleSheet("""
            background:#428bca;
            color:white;
            font-size:16px;
            padding-left:15px;
            border-radius:3px;
        """)
        title.setMinimumWidth(190)

        top_bar.addWidget(title)
        top_bar.addStretch()

        active_label = QLabel("Active")
        active_label.setStyleSheet("""
            color:green;
            font-size:15px;
        """)

        edit_btn = QPushButton("✎")
        edit_btn.setFixedSize(32, 32)
        edit_btn.setStyleSheet("""
            QPushButton{
                border:none;
                color:#428bca;
                font-size:22px;
                background:transparent;
            }
        """)

        top_bar.addWidget(active_label)
        top_bar.addWidget(edit_btn)

        left_layout.addLayout(top_bar)

        # FORM AREA
        form_frame = QFrame()
        form_frame.setStyleSheet("""
            QFrame{
                background:#efefef;
            }

            QLabel{
                font-size:15px;
                font-weight:bold;
                color:black;
            }

            QLineEdit, QTextEdit, QComboBox{
                background:white;
                border:1px solid #c8c8c8;
                border-radius:5px;
                padding:8px;
                font-size:14px;
            }

            QLineEdit{
                min-height:32px;
            }

            QComboBox{
                min-height:34px;
            }

            QTextEdit{
                min-height:110px;
            }
        """)

        grid = QGridLayout(form_frame)
        grid.setHorizontalSpacing(20)
        grid.setVerticalSpacing(14)

        # ================= INPUTS =================
        self.id_input = QLineEdit()

        self.name_input = QLineEdit()

        self.code_input = QLineEdit()

        self.category_combo = QComboBox()
        self.category_combo.addItems([
            "Spare Parts Supplier",
            "General Supplier",
            "Retail Supplier"
        ])

        self.type_combo = QComboBox()
        self.type_combo.addItems([
            "Local",
            "International"
        ])

        self.notes_input = QTextEdit()

        add_btn = QPushButton("+")
        add_btn.setFixedSize(34, 34)
        add_btn.setStyleSheet("""
            QPushButton{
                background:#00cc00;
                color:white;
                border:none;
                border-radius:17px;
                font-size:20px;
                font-weight:bold;
            }
        """)

        # ================= LABELS =================
        grid.addWidget(QLabel("ID"), 0, 0)
        grid.addWidget(self.id_input, 0, 1)

        grid.addWidget(QLabel("Name *"), 1, 0)
        grid.addWidget(self.name_input, 1, 1)

        grid.addWidget(QLabel("Code"), 2, 0)
        grid.addWidget(self.code_input, 2, 1)

        grid.addWidget(QLabel("Category *"), 3, 0)

        category_layout = QHBoxLayout()
        category_layout.setContentsMargins(0, 0, 0, 0)
        category_layout.addWidget(self.category_combo)
        category_layout.addWidget(add_btn)

        category_widget = QWidget()
        category_widget.setLayout(category_layout)

        grid.addWidget(category_widget, 3, 1)

        grid.addWidget(QLabel("Type"), 4, 0)
        grid.addWidget(self.type_combo, 4, 1)

        grid.addWidget(QLabel("Notes"), 5, 0)
        grid.addWidget(self.notes_input, 5, 1)

        left_layout.addWidget(form_frame)

        # ======================================================
        # RIGHT SIDE
        # ======================================================
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)

        tabs = QTabWidget()
        tabs.setStyleSheet("""
            QTabWidget::pane{
                border:1px solid #b8c7d6;
                background:#dce6f1;
            }

            QTabBar::tab{
                background:transparent;
                padding:10px 25px;
                font-size:15px;
                color:black;
            }

            QTabBar::tab:selected{
                background:#428bca;
                color:white;
            }
        """)

        # ================= ADDRESS TAB =================
        address_tab = QWidget()
        address_layout = QVBoxLayout(address_tab)

        top_green = QPushButton("+")
        top_green.setFixedSize(28, 28)
        top_green.setStyleSheet("""
            QPushButton{
                background:#00cc00;
                color:white;
                border:none;
                border-radius:14px;
                font-size:18px;
                font-weight:bold;
            }
        """)

        address_layout.addWidget(top_green, alignment=Qt.AlignLeft)

        address_form = QWidget()
        address_form.setStyleSheet("""
            QLabel{
                font-size:15px;
                font-weight:bold;
            }

            QLineEdit, QTextEdit{
                background:white;
                border:1px solid #c8c8c8;
                border-radius:5px;
                padding:8px;
                font-size:14px;
            }

            QLineEdit{
                min-height:32px;
            }
        """)

        address_grid = QGridLayout(address_form)
        address_grid.setHorizontalSpacing(18)
        address_grid.setVerticalSpacing(16)

        self.check_default = QCheckBox()

        self.place_input = QLineEdit()
        self.place_input.setPlaceholderText("Home/Office...")
        self.address_input = QTextEdit()
        self.mobile_input = QLineEdit()
        self.phone_input = QLineEdit()
        address_grid.addWidget(self.check_default, 0, 0)

        address_grid.addWidget(QLabel("Place *"), 0, 1)
        address_grid.addWidget(self.place_input, 0, 2)

        address_grid.addWidget(QLabel("Address *"), 1, 1)
        address_grid.addWidget(self.address_input, 1, 2)

        address_grid.addWidget(QLabel("Mobile"), 2, 1)
        address_grid.addWidget(self.mobile_input, 2, 2)

        address_grid.addWidget(QLabel("Phone 1"), 3, 1)
        address_grid.addWidget(self.phone_input, 3, 2)

        address_layout.addWidget(address_form)

        # ================= CONTACT TAB =================
        contact_tab = QWidget()
        tabs.addTab(address_tab, "Address")
        tabs.addTab(contact_tab, "Contacts")
        right_layout.addWidget(tabs)

        # ======================================================
        # ADD TO MAIN LAYOUT
        # ======================================================
        main_layout.addWidget(left_widget, 55)
        main_layout.addWidget(right_widget, 45)

        # ================= SAVE BUTTON =================
        save_btn = QPushButton("SAVE")
        save_btn.setFixedHeight(42)
        save_btn.setMaximumWidth(120)
        save_btn.setStyleSheet("""
            QPushButton{
                background:#428bca;
                color:white;
                font-size:16px;
                font-weight:bold;
                border:none;
                border-radius:5px;
                padding:10px;
            }

            QPushButton:hover{
                background:#3071a9;
            }
        """)

        left_layout.addWidget(save_btn)

        # ================= BUTTON ACTION =================
        save_btn.clicked.connect(self.save_data)

    # ======================================================
    # GET INPUT VALUES
    # ======================================================
    def add_supplier(self, data):
        self.cursor.execute("""
        INSERT INTO supplier (
        name, code, category, type, notes, place, address, mobile, phone
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)
        self.conn.commit()
        return self.cursor.lastrowid
        
    def save_data(self):
        data = {
        "Name": self.name_input.text(),
        "Code": self.code_input.text(),
        "Category": self.category_combo.currentText(),
        "Type": self.type_combo.currentText(),
        "Notes": self.notes_input.toPlainText(),
        "Place": self.place_input.text(),
        "Address": self.address_input.toPlainText(),
        "Mobile": self.mobile_input.text(),
        "Phone": self.phone_input.text(),
    }
        values = (
        str(data["Name"]),
        str(data["Code"]),
        str(data["Category"]),
        str(data["Type"]),
        str(data["Notes"]),
        str(data["Place"]),
        str(data["Address"]),
        str(data["Mobile"]),
        str(data["Phone"])
    )
        print("\n===== FORM DATA =====")
        self.add_supplier(values)
        # for key, value in data.items():
        #     print(f"{key}: {value}")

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
        elif self.module_name == "Supplier":
            self.supplier_window = SupplierForm()
            self.supplier_window.show()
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

            ("🏦", "Supplier"),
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
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps)

    app = QApplication(sys.argv)

    app.setFont(QFont("Roboto", 11))
    app.setStyle('Fusion')

    window = PurchaseInvoiceUI()
    window.showMaximized()

    sys.exit(app.exec_())