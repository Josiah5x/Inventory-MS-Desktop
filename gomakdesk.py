import sys, datetime
import num2words
from collections import defaultdict
import math
import sqlite3
from PyQt5.QtCore import Qt
from PyQt5 import QtCore, QtGui, QtWidgets
from PyQt5.QtGui import QFont, QIcon, QColor
from PyQt5.QtWidgets import (
    QApplication,
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QTextEdit, QHBoxLayout, QVBoxLayout,QAbstractItemView,
    QGridLayout, QFrame, QTableWidget, QTableWidgetItem,
    QHeaderView, QTabWidget,QCalendarWidget,QWidget,QLabel,QPushButton,QSizePolicy,
    QVBoxLayout,QHBoxLayout,QGridLayout,QDialog,QFrame,QMessageBox,QCompleter,QFormLayout,QCheckBox
)

class InvoiceUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Invoice")
        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()
        self.invalid_cell = None 
        self.NONE_OPTION = ["--None--"]
        self.INVOICES_TYPE = "Purchase_Invoice"
        self.current_year = str(datetime.datetime.now().year)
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

            QTableWidget {
            background-color: #FFFFFF;
            border: 1px solid #CCCCCC;
            border-radius: 4px;
            }
            QTableWidget::item:selected {
                background-color: #E0EEF9; /* Subtle selection highlight color */
                color: #000000;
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
        top_bar.setFixedHeight(40)
        top_bar.setStyleSheet("background:orange;")

        top_layout = QHBoxLayout(top_bar)
        top_layout.setContentsMargins(20, 10, 20, 10)

        menu = QLabel("☰")
        menu.setStyleSheet("color:white;font-size:15px;font-weight:900;")

        title = QLabel("PURCHASE INVOICES")
        title.setStyleSheet("""
            color:white;
            font-size:15px;
            font-weight:300;
        """)

        user = QLabel(".user.")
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
        action_bar.setFixedHeight(40)
        action_bar.setStyleSheet("background:#575757;")

        action_layout = QHBoxLayout(action_bar)
        action_layout.setContentsMargins(5, 1, 1, 1)
        action_layout.setSpacing(5)

        new_btn = QPushButton("➕ New")
        new_btn.setFixedHeight(35)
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
        save_btn.setFixedHeight(35)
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
        tabs.setTabsClosable(True)
        tabs.setStyleSheet("QTabBar::tab { height: 10px;}")
        
        # ================= MAIN CONTENT =================
        content_layout = QVBoxLayout(invoice_tab)
        content_layout.setContentsMargins(0, 0, 0, 50)

        self.top_content = QHBoxLayout()
        self.top_content.setSpacing(0)
        

        # ================= LEFT FORM =================
        frame1 = QFrame(self)
        frame1.setGeometry(QtCore.QRect(30, -10, 1011, 251))
        # frame1.setFrameShape(QtWidgets.QFrame.StyledPanel)
        # frame1.setFrameShadow(QtWidgets.QFrame.Raised)
        frame1.setObjectName("frame1")

        self.verticalLayoutWidget = QtWidgets.QWidget(frame1)
        self.verticalLayoutWidget.setGeometry(QtCore.QRect(10, 10, 491, 235))
        self.verticalLayoutWidget.setObjectName("verticalLayoutWidget")
        
        # --- Create Master Vertical Layout ---
        main_vbox_1 = QVBoxLayout(self.verticalLayoutWidget)
        main_vbox_1.setContentsMargins(0, 0, 0, 0)

        # 1. Invoice Row
        invoice_row = QHBoxLayout()
        invoice_label = QLabel("Invoice")
        invoice_label.setFixedWidth(80) # Lock label width so inputs line up perfectly
        
        self.invoice_code = QLineEdit("PU")
        self.invoice_year = QLineEdit(self.current_year)
        self.invoice_number = QLineEdit()

        self.invoice_code.setFixedHeight(35)
        self.invoice_year.setFixedHeight(35)
        self.invoice_number.setFixedHeight(35)
        
        self.invoice_code.setFixedWidth(122)
        self.invoice_year.setFixedWidth(122)
        self.invoice_number.setFixedWidth(120) # 380 total minus fields and 6px gaps

        invoice_sub_layout = QHBoxLayout()
        # invoice_sub_layout.setSpacing(6)
        invoice_sub_layout.addWidget(self.invoice_code)
        invoice_sub_layout.addWidget(self.invoice_year)
        invoice_sub_layout.addWidget(self.invoice_number)

        invoice_row.addWidget(invoice_label)
        invoice_row.addLayout(invoice_sub_layout)

        invoice_row.addStretch(1) # Pushes everything smoothly to the left
        main_vbox_1.addLayout(invoice_row)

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
        main_vbox_1.addLayout(date_row)

        # 3. Supplier Row
        supplier_row = QHBoxLayout()
        supplier_label = QLabel("Supplier *")
        supplier_label.setFixedWidth(80)
        
        self.supplier = QComboBox()
        # self.supplier.addItems(self.NONE_OPTION)
        self.supplier.blockSignals(True)
        self.supplier.addItem("--None--", None)
        self.supplier.setFixedHeight(35)
        self.supplier.setFixedWidth(380)

        supplier_row.addWidget(supplier_label)
        supplier_row.addWidget(self.supplier)
        supplier_row.addStretch(1)
        main_vbox_1.addLayout(supplier_row)

        # 4. Address Row
        address_row = QHBoxLayout()
        address_label = QLabel("Address *")
        address_label.setFixedWidth(80)
        
        self.address = QTextEdit()
        self.address.setText("--Non--")
        self.address.setFixedHeight(60)
        self.address.setFixedWidth(380)

        address_row.addWidget(address_label)
        address_row.addWidget(self.address)
        address_row.addStretch(1)
        main_vbox_1.addLayout(address_row)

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
        main_vbox_1.addLayout(project_row)
        
        
        # ////////////////////////////////////////////////////////////////////
        self.verticalLayoutWidget_2 = QtWidgets.QWidget(frame1)
        self.verticalLayoutWidget_2.setGeometry(QtCore.QRect(520, 50, 491, 235))
        self.verticalLayoutWidget_2.setObjectName("verticalLayoutWidget_2")

        main_vbox_2 = QVBoxLayout(self.verticalLayoutWidget_2)
        main_vbox_2.setContentsMargins(0, 0, 0, 100)
        
        # Consistent label width for perfect form alignment
        LABEL_WIDTH = 120
        INPUT_WIDTH = 210
        INPUT_HEIGHT = 35
        self.NONE_OPTION = ["--None--"]

        # 1. Supplier Invoice Row
        supplier_invoice_row = QHBoxLayout()
        supplier_invoice_label = QLabel("Supplier Invoice")
        supplier_invoice_label.setFixedWidth(LABEL_WIDTH)

        self.supplier_invoice = QLineEdit()
        self.supplier_invoice.setFixedHeight(INPUT_HEIGHT)
        self.supplier_invoice.setFixedWidth(INPUT_WIDTH)

        supplier_invoice_row.addWidget(supplier_invoice_label)
        supplier_invoice_row.addWidget(self.supplier_invoice)
        supplier_invoice_row.addStretch(0)  # Added stretch to match other rows
        main_vbox_2.addLayout(supplier_invoice_row)

        # 2. Currency Row
        currency_row = QHBoxLayout()
        currency_label = QLabel("Currency *")
        currency_label.setFixedWidth(LABEL_WIDTH)  # FIXED: Target correct variable & use consistent width

        self.currency = QComboBox()
        self.currency.addItems(self.NONE_OPTION + ["NGN", "USD", "EUR"])
        self.currency.setFixedHeight(INPUT_HEIGHT)
        self.currency.setFixedWidth(INPUT_WIDTH)

        currency_row.addWidget(currency_label)
        currency_row.addWidget(self.currency)
        currency_row.addStretch(0)
        main_vbox_2.addLayout(currency_row)

        # 3. Credit Facility Row
        credits_fercility_row = QHBoxLayout()
        credits_fercility_label = QLabel("Credit Facility *")
        credits_fercility_label.setFixedWidth(LABEL_WIDTH)  # FIXED: Use consistent width
        
        self.credits_fercility = QComboBox()
        self.credits_fercility.addItems(self.NONE_OPTION + ["CREDIT", "CASH", "30 Days"])
        self.credits_fercility.setFixedHeight(INPUT_HEIGHT)
        self.credits_fercility.setFixedWidth(INPUT_WIDTH)
        
        credits_fercility_row.addWidget(credits_fercility_label)
        credits_fercility_row.addWidget(self.credits_fercility)
        credits_fercility_row.addStretch(1)
        main_vbox_2.addLayout(credits_fercility_row)

     
 # ================= SUMMARY PANEL =================
 # ////////////////////////////////////////////////////////////////////
        self.verticalLayoutWidget_3 = QtWidgets.QWidget(frame1)
        self.verticalLayoutWidget_3.setGeometry(QtCore.QRect(900, 5, 491, 235))
        self.verticalLayoutWidget_3.setObjectName("verticalLayoutWidget_3")

        main_vbox_3 = QVBoxLayout(self.verticalLayoutWidget_3)
        main_vbox_3.setContentsMargins(0, 0, 60, 0)

        summary = QFrame()
        # Cleaned up borders: Explicit border constraints protect inner elements from inheriting container outlines
        summary.setStyleSheet("""
            QFrame {
                background: #dfeaf4;
                border-radius: 10px;
                border: none;
            }
        """)

        # Add padding inside the summary card so text does not clip against the round edges
        self.summary_layout = QVBoxLayout(summary)
        self.summary_layout.setContentsMargins(15, 15, 50, 15)

        self.amount_top = QLabel("Amount: 0.00")
        self.amount_top.setStyleSheet("font-size:20px; font-weight:600; background:transparent;")

        self.discount_label = QLabel("Discount")
        self.discount_label.setStyleSheet("font-size:15px; font-weight:600; background:transparent;")

        # Style sheet override ensures input fields look clean inside colored background cards
        self.discount_input = QLineEdit("0.00")
        self.discount_input.setFixedHeight(35)
        self.discount_input.setFixedWidth(205)
        self.discount_input.setStyleSheet("""
            QLineEdit { 
                background: white; 
                border: 1px solid #b0c4de; 
                border-radius: 5px; 
                padding-left: 5px; 
            }
        """)

        self.vat_label = QLabel("VAT")
        self.vat_label.setStyleSheet("font-size:15px; font-weight:600; background:transparent;")

        self.line = QFrame()
        self.line.setFrameShape(QFrame.HLine)
        # Fixed: Explicit height constraints ensure horizontal rule line dividers draw correctly
        self.line.setFrameShadow(QFrame.Sunken)
        self.line.setStyleSheet("background: #ffcccc; max-height: 1px; min-height: 1px;")

        # FIXED: Created a horizontal layout box to display NGN and Total amount side-by-side
        total_row_layout = QHBoxLayout()
        
        self.ngn = QLabel("NGN")
        self.ngn.setStyleSheet("font-size:15px; font-weight:600; color:black; background:transparent;")

        self.total = QLabel("0.00")
        self.total.setAlignment(Qt.AlignRight)
        self.total.setStyleSheet("font-size:20px; font-weight:600; color:#444; background:transparent;")
        
        total_row_layout.addWidget(self.ngn)
        total_row_layout.addWidget(self.total)

        self.unpaid = QLabel("Unpaid 0.00")
        self.unpaid.setAlignment(Qt.AlignRight)
        self.unpaid.setStyleSheet("font-size:20px; color:#2d7dd2; background:transparent;")

        # Build internal layout structure inside summary frame container card
        self.summary_layout.addWidget(self.amount_top)
        self.summary_layout.addSpacing(0)
        self.summary_layout.addWidget(self.discount_label)
        self.summary_layout.addWidget(self.discount_input)
        self.summary_layout.addSpacing(0)
        self.summary_layout.addWidget(self.vat_label)
        self.summary_layout.addSpacing(0)
        self.summary_layout.addWidget(self.line)
        self.summary_layout.addSpacing(5)
        self.summary_layout.addLayout(total_row_layout) # Added row wrapper layout box
        self.summary_layout.addSpacing(0)
        self.summary_layout.addWidget(self.unpaid)

        # FIXED: Registered your styled summary component card back into your main layout box tree 
        main_vbox_3.addWidget(summary)


        main_vbox_3.addWidget(summary)

        self.top_content.addWidget(frame1)
        # self.top_content.addWidget(summary, 1)
        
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
            self.cursor.execute(f"SELECT supplier_name FROM products WHERE product_code = {supplier_name}")
            return self.cursor.fetchall()
        def get_Allpurchaseinvoice(self):
            self.cursor.execute("SELECT * FROM purchaseinvoice")
            return self.cursor.fetchall()

        # ================= TABLE =================
        self.table = QTableWidget()
        self.table.setColumnCount(11)
        self.table.setColumnWidth(0, 10)
        self.table.setColumnWidth(1, 210)
        self.table.setColumnWidth(2, 150)
        self.table.setColumnWidth(3, 120)
        self.table.setColumnWidth(4, 100)
        self.table.setColumnWidth(10, 120)
        self.table.setFixedHeight(250)
        self.table.setHorizontalHeaderLabels([
            "","Product", "Description", "Warehouse",
            "Quantity", "Unit", "Unit Price", "Amount",	"Disc%","Discount", "Gross Amount"
        ])

        # Optional: double click row to delete
        # self.table.doubleClicked.connect(self.remove_row)
        header_item = QTableWidgetItem("")
        header_item.setIcon(QIcon("icons/add_32x32.png"))
        self.table.setHorizontalHeaderItem(0, header_item)
        self.table.horizontalHeader().sectionClicked.connect(self.onHeader)
        self.table.currentCellChanged.connect(self.handle_column_selection_change)


        # ===== PRODUCTS =====
        self.product_data = get_Allproduct()
        self.supplier_data = get_AllSupplier()
        # data =[row[1] for row in self.supplier_data]
        # non =["--None--"]
        # self.supplier.addItems(non+data)

        # Loop through the set of tuples
        # print(self.supplier_data)
        for row in self.supplier_data:
            company_name = row[1]    # Index 0: 1, 2
            company_address = row[7]  # Index 1: 
            self.supplier.addItem(company_name, company_address)

        self.supplier.blockSignals(False)
        self.supplier.currentIndexChanged.connect(self.on_selection_changed)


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
        self.warehouses = {
            "Kuje Store": "Kuje Store"
            }

        self.add_row()
        save_btn.clicked.connect(self.save_data)
        # print(self.get_purchaseinvoice())

        # ================= ADD TO MAIN =================
        content_layout.addLayout(self.top_content)
        content_layout.addSpacing(0)
        content_layout.addWidget(self.table)

        main_layout.addWidget(top_bar)
        main_layout.addWidget(action_bar)
        main_layout.addWidget(tabs)

    def on_selection_changed(self):
        # Prints the unique ID (e.g., 1 or 2)
        selected_id = self.supplier.currentData()
        self.address.setText(selected_id)
        # print(f"Selected Key/ID: {selected_id}")
    #======== Get data data ========
    def get_invoice(self):
        self.cursor.execute("SELECT * FROM invoice")
        return self.cursor.fetchall()
    #======== save data ========


    def generate_next_invoice_number(self):
        """
        Looks into the database to find the last assigned invoice number for the 
        current calendar year and increments it by 1 to create a unique sequence.
        """
        # 1. Grab the current calendar year (e.g., 2026)
        current_year = str(datetime.datetime.now().year)
        
        # 2. Extract the highest numerical value assigned to an invoice in this specific year
        self.cursor.execute("""
            SELECT MAX(CAST(invoice_number AS INTEGER)) 
            FROM invoice 
            WHERE invoice_year = ?
        """, (current_year,))
        
        result = self.cursor.fetchone()[0]
        
        # 3. Calculate the next sequential integer step
        if result is None:
            next_num = 1  # This is the very first invoice for this fiscal year
        else:
            next_num = int(result) + 1  # Step up by 1 sequential digit increment
            
        # 4. Formats integer into a 4-digit padded code string (e.g., 1 -> "0001", 12 -> "0012")
        formatted_number = f"{next_num:04d}"
        
        return formatted_number

    def save_or_update_invoice_transaction(self, form_payload, items_list):
        """
        Unified Form Payload Transaction:
        - If form_payload['invoice_number'] exists in DB -> Updates it.
        - If form_payload['invoice_number'] is blank -> Generates a new number and inserts it.
        
        Expected form_payload structure:
        form_payload = {
            "invoice_code": "INV",
            "invoice_year": "2026",
            "invoice_number": self.supplier_invoice.text().strip(),
            "doc_date": self.date_input.text().strip(),
            "supplier": self.supplier_input.text().strip(),
            "address": self.address_input.text().strip(),
            "project": self.project_input.text().strip(),
            "currency": self.currency.currentText(),
            "credit_facility": self.credits_fercility.currentText(),
            "invoice_status": "Unpaid"
        }
        """
        try:
            # Check if the user provided an invoice number
            provided_number = form_payload["invoice_number"].strip()
            print(provided_number)
            
            # =================================================================
            # WAY 1: UPDATE AN EXISTING INVOICE RECORD
            # =================================================================
            if provided_number:
                self.cursor.execute("SELECT id FROM invoice WHERE invoice_number = ?", (provided_number,))
                result = self.cursor.fetchone()
                
                if result:
                    invoice_id = result[0]
                    
                    # Add the ID dynamically into our payload dict for processing
                    form_payload["id"] = invoice_id
                    
                    self.cursor.execute("""
                        UPDATE invoice SET 
                            doc_date = :doc_date, 
                            supplier = :supplier,
                            address = :address,
                            project = :project,
                            currency = :currency,
                            credit_facility = :credit_facility,
                            invoice_status = :invoice_status,
                            updated_at = CURRENT_TIMESTAMP
                        WHERE id = :id
                    """, form_payload)
                    
                    # Clear out old nested line items to prevent leftovers or duplicates
                    self.cursor.execute("DELETE FROM invoiceitems WHERE invoice_id = ?", (invoice_id,))
                    print(f"Way 1: Updated Invoice {provided_number}. Old child rows cleared.")
                else:
                    QMessageBox.warning(self, "Validation Error", f"Invoice number '{provided_number}' was not found to update.")
                    return None

            # =================================================================
            # WAY 2: CREATE A BRAND NEW INVOICE RECORD
            # =================================================================
            else:
                # Generate the next safe unique code sequence automatically
                generated_number = self.generate_next_invoice_number()
                
                # Inject the clean generated string straight back into our payload dictionary object
                form_payload["invoice_number"] = generated_number
                
                self.cursor.execute("""
                    INSERT INTO invoice (
                        invoice_code, invoice_year, invoice_number, doc_date, 
                        supplier, address, project, currency, credit_facility, invoice_status
                    ) VALUES (
                        :invoice_code, :invoice_year, :invoice_number, :doc_date, 
                        :supplier, :address, :project, :currency, :credit_facility, :invoice_status
                    )
                """, form_payload)
                
                invoice_id = self.cursor.lastrowid
                provided_number = generated_number
                print(f"Way 2: New invoice created. Sequence assigned: {provided_number}")

            # =================================================================
            # CHILD OPERATIONS: Save lines to your invoiceitems child table
            # =================================================================
            compiled_items = []
            for item in items_list:
                compiled_items.append((
                    invoice_id, item['product_id'], item['description'], item['warehouse'],
                    item['quantity'], item['unit'], item['unit_price'], 
                    item['discount_percentage'], item['vat_percentage'],
                    item['amount'], item['discount'], item['net_amount']
                ))
                
            self.cursor.executemany("""
                INSERT INTO invoiceitems (
                    invoice_id, product_id, description, warehouse,
                    quantity, unit, unit_price, discount_percentage, vat_percentage,
                    amount, discount, net_amount
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """, compiled_items)

            # Commit everything securely at once!
            self.conn.commit()
            QMessageBox.information(self, "Success", f"Invoice '{provided_number}' processed successfully!")
            self.invoice_number.setText(provided_number)
            return invoice_id

        except sqlite3.Error as e:
            self.conn.rollback()  # Wipe out structural operations changes if errors pop up
            QMessageBox.critical(self, "Database Error", f"Could not complete multi-row transaction execution:\n{e}")
            return None

    def commit_invoice_pipeline(self, form_payload):
        max_retries = 3
        for attempt in range(max_retries):
            try:
                # Re-fetch the latest code sequence at the exact split-second of clicking save
                fresh_invoice_num = self.generate_next_invoice_number()
                form_payload[2] = fresh_invoice_num
                
                self.cursor.execute("""
                    INSERT OR REPLACE INTO invoice(
                    invoice_code, invoice_year, invoice_number, doc_date,
                    supplier, address, project, currency, credit_facility, invoice_status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, form_payload)
                self.conn.commit()
                return self.cursor.lastrowid
                
            except sqlite3.IntegrityError as e:
                self.conn.rollback()
                if "UNIQUE constraint failed" in str(e) and attempt < max_retries - 1:
                    # If someone else snagged the number a millisecond prior, loop back and try the next incremental step
                    continue
                else:
                    raise QMessageBox.critical(self, "Database Error", f"An unexpected error occurred:\n{e}")

    def add_invoice(self, data):
        try:

            self.cursor.execute("""
            INSERT INTO invoice(
                invoice_code, invoice_year, invoice_number, doc_date,
                supplier, address, project, currency, credit_facility, invoice_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, data)
            self.conn.commit()
            return self.cursor.lastrowid
        except sqlite3.IntegrityError as e:
            self.conn.rollback() # Cancel transaction queue
            
            if "UNIQUE constraint failed: invoice.invoice_number" in str(e):
            # Error Alert for Duplicate Entries
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Duplicate Invoice Number")
                msg.setText("The Invoice Number you entered already exists.")
                msg.setInformativeText("Please check your records and provide a unique number.")
                
                # Apply your clean app theme styling if desired
                msg.setStyleSheet("QLabel{ font-size: 13px; } QPushButton{ width: 80px; height: 28px; }")
                msg.exec_()
        else:
            QMessageBox.critical(self, "Database Error", f"An unexpected error occurred:\n{e}")
    #======== Get data data ========
    def get_invoiceitems(self):
        self.cursor.execute("SELECT * FROM invoiceitems")
        return self.cursor.fetchall()
    #======== save data ========
    def add_invoiceitems(self, data):
        self.cursor.execute("""
        INSERT INTO invoiceitems (
        invoice_id, self.product_id, description, warehouse, 
        quantity, unit, unit_price, discount_percentage, 
        vat_percentage, amount, discount, net_amount
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)
        self.conn.commit()
        return self.cursor.lastrowid
    
    def save_data(self):
    
        # invoice_data = [
        #     self.invoice_code.text(),
        #     self.invoice_year.text(),
        #     self.invoice_number.text(),
        #     self.doc_date.text(),
        #     self.supplier.currentText(),
        #     self.address.toPlainText(),
        #     self.project.text(),
        #     self.currency.currentText(),
        #     self.credits_fercility.currentText(),
        #     self.INVOICES_TYPE
        # ]

        form_payload = {
            "invoice_code": self.invoice_code.text().strip(),
            "invoice_year": self.invoice_year.text().strip(),
            "invoice_number": self.invoice_number.text().strip(),
            "doc_date": self.doc_date.text().strip(),
            "supplier": self.supplier.currentText().strip(),
            "address": self.address.toPlainText().strip(),
            "project": self.project.text().strip(),
            "currency": self.currency.currentText(),
            "credit_facility": self.credits_fercility.currentText(),
            "invoice_status": self.INVOICES_TYPE
        }
        # print(invoice_data)
        # parent_invioce_id = self.save_or_update_invoice_transaction(form_payload)
        # print("###",id)
        items_range = []

        # Iterate through every row currently in your table
        for row in range(self.table.rowCount()):
            # Initialize variables with fallback defaults
            product = description = warehouse = unit = ""
            qty = unit_price = amount = disc_pct = discount = net_amount = 0.0
            
            # Track if this specific row has any validation errors
            row_has_errors = False

            # Helper function to reset styles and extract widget text
            def get_widget_safely(col_idx, expected_type):
                widget = self.table.cellWidget(row, col_idx)
                if widget:
                    # Reset stylesheet to default to clear previous error highlights
                    widget.setStyleSheet("") 
                    if isinstance(widget, expected_type):
                        return widget
                return None

            # Helper function to highlight fields and show targeted alerts
            def handle_widget_error(col_idx, field_name, expected_format):
                nonlocal row_has_errors
                row_has_errors = True
                widget = self.table.cellWidget(row, col_idx)
                if widget:
                    widget.setStyleSheet("border: 1px solid red; background-color: #FFCCCC;")
                
                # Install the event filter to lock Tab and Enter keys
                widget.installEventFilter(self)
                
                # Monitor typing to unlock the UI as soon as changes begin
                if hasattr(widget, 'textChanged'):
                    widget.textChanged.connect(self.clear_cell_error)
                QMessageBox.warning(
                    self,
                    "Input Error",
                    f"Row {row + 1}, Column '{field_name}': Invalid value.\nExpected format: {expected_format}"
                )


            # --- Column 1: Product ---
            p_widget = get_widget_safely(1, QLineEdit)
            if p_widget:
                product = p_widget.text().strip()

            # --- Column 2: Description ---
            d_widget = get_widget_safely(2, QLineEdit)
            if d_widget:
                description = d_widget.text().strip()
            elif self.table.cellWidget(row, 2): # Caught the original bug if it's still a QLineEdit
                handle_widget_error(2, "Description", "...")

            # --- Column 3: Warehouse ---
            wh_widget = get_widget_safely(3, QComboBox)
            if wh_widget:
                warehouse = wh_widget.currentText()

            # --- Column 4: Qty ---
            qty_widget = get_widget_safely(4, QLineEdit)
            if qty_widget:
                txt = qty_widget.text().strip()
                if txt:
                    try:
                        qty = float(txt)
                    except ValueError:
                        handle_widget_error(4, "Qty", "Number (e.g., 10 or 1.5)")

            # --- Column 5: Unit ---
            u_widget = get_widget_safely(5, QComboBox)
            if u_widget:
                unit = u_widget.currentText()

            # --- Column 6: Unit Price ---
            price_widget = get_widget_safely(6, QLineEdit)
            if price_widget:
                txt = price_widget.text().strip()
                if txt:
                    try:
                        unit_price = float(txt)
                    except ValueError:
                        handle_widget_error(6, "Unit Price", "Currency/Number (e.g., 45.50)")

            # --- Column 7: Amount ---
            amt_widget = get_widget_safely(7, QLineEdit)
            if amt_widget:
                txt = amt_widget.text().strip()
                if txt:
                    try:
                        amount = float(txt)
                    except ValueError:
                        handle_widget_error(7, "Amount", "Number")

            # --- Column 8: Disc% ---
            dp_widget = get_widget_safely(8, QLineEdit)
            if dp_widget:
                txt = dp_widget.text().strip()
                if txt:
                    try:
                        disc_pct = float(txt)
                    except ValueError:
                        handle_widget_error(8, "Disc%", "Percentage (e.g., 15.0)")

            # --- Column 9: Discount (Value) ---
            dv_widget = get_widget_safely(9, QLineEdit)
            if dv_widget:
                txt = dv_widget.text().strip()
                if txt:
                    try:
                        discount = float(txt)
                    except ValueError:
                        handle_widget_error(9, "Discount Value", "Number")

            # --- Column 10: Gross Amount ---
            gross_widget = get_widget_safely(10, QLineEdit)
            if gross_widget:
                txt = gross_widget.text().strip()
                if txt:
                    try:
                        net_amount = float(txt)
                    except ValueError:
                        handle_widget_error(10, "Gross Amount", "Number")

            # If this row had errors, skip appending it to prevent corrupted data
            if row_has_errors:
                continue

            # --- Pack cleanly if validation passed ---
            row_tuple = (
                self.product_id,
                product, 
                description, 
                warehouse, 
                qty, 
                unit, 
                unit_price, 
                amount, 
                disc_pct, 
                discount, 
                net_amount,
            )

            # data_range.append(row_tuple)

            item_dict = {
                "product_id": self.product_id,
                "description": description,
                "warehouse": warehouse,
                "quantity": qty,
                "unit": unit,
                "unit_price": unit_price,
                "amount": amount,
                "discount_percentage": disc_pct,
                "vat_percentage": 0.00,
                "discount": amount,
                "net_amount": net_amount
            }
            items_range.append(item_dict)

        # print(items_range)
        self.save_or_update_invoice_transaction(form_payload,items_range)


    # ===== ADD ROW =====
    def add_row(self):
        row = self.table.rowCount()
        self.table.insertRow(row)
        # 🔍 QLineEdit with dropdown
        self.product_input = QLineEdit()
        self.product_input.setPlaceholderText("Search product...")
        self.product_dict = {row[0]: f"{row[1]} - {row[2]}" for row in self.product_data}
        print(self.product_dict)
        items = list(self.product_dict.values())
        completer = QCompleter(items)
        completer.setCaseSensitivity(Qt.CaseInsensitive)
        completer.setFilterMode(Qt.MatchContains)
        self.product_input.setCompleter(completer)
        # Show dropdown while typing
        self.product_input.textEdited.connect(lambda: completer.complete())
        # When selected
        self.product_input.editingFinished.connect(
            lambda r=row, le=self.product_input: self.product_selected(r, le.text())
        )
        self.table.setCellWidget(row, 1, self.product_input)
        # /////////////////
        
        self.description = QLineEdit()
        self.table.setCellWidget(row, 2, self.description)
        # ///////////////
        self.warehouse = QComboBox()
        self.warehouse.setEditable(True)
        self.table.setCellWidget(row, 3, self.warehouse)
        items = list(self.warehouses.values())
        self.warehouse.addItems(items)
        # ////////////
        self.quantity = QLineEdit()
        # self.quantity.setText("0.0")
        self.table.setCellWidget(row, 4, self.quantity)
        # ////////////
        self.unit = QComboBox()
        self.table.setCellWidget(row, 5, self.unit)
        items = list(self.units.values())
        self.unit.addItems(items)
        # ////////////
        self.unit_prices = QLineEdit()
        # self.unit_prices.setText("0.0")
        self.table.setCellWidget(row, 6, self.unit_prices)
        # ////////////
        self.amount = QLineEdit()
        # self.amount.setText("0.0")
        self.table.setCellWidget(row, 7, self.amount)
        # ////////////
        self.vat_percentages = QLineEdit()
        # self.vat_percentages.setText("0.0")
        self.table.setCellWidget(row, 8, self.vat_percentages)
        # ////////////
        self.discount_percentage = QLineEdit()
        # self.discount_percentage.setText("0.0")
        self.table.setCellWidget(row, 9, self.discount_percentage)
        # ////////////
        self.gross_amount = QLineEdit()
        # self.gross_amount.setText("0.0")
        self.table.setCellWidget(row, 10, self.gross_amount)
        # ////////////

    def onHeader(self, index):
        if index == 0:
            self.add_row()

    # ===== HANDLE CHANGE (FIXED) =====
    def handle_column_selection_change(
        self,
        current_row,
        current_column,
        previous_row,
        previous_column):

        # Ignore first selection
        if previous_row < 0 or previous_column < 0:
            return

        widget = self.table.cellWidget(previous_row, previous_column)

        if widget:
            widget.setStyleSheet("")

        # ==========================================
        # VALIDATE NUMERIC COLUMNS
        # ==========================================

        numeric_columns = {
            4: "Qty",
            6: "Unit Price",
            7: "Amount",
            8: "Disc %",
            9: "Discount",
            10: "Gross Amount"
        }

        if previous_column in numeric_columns:

            if isinstance(widget, QLineEdit):

                text = widget.text().strip()

                if text:

                    try:
                        float(text)

                    except ValueError:

                        widget.setStyleSheet("""
                            border: 1px solid red;
                            background-color: #FFCCCC;
                        """)

                        QMessageBox.warning(
                            self,
                            "Input Error",
                            f"Row {previous_row + 1}\n\n"
                            f"'{numeric_columns[previous_column]}' "
                            f"must be a valid number."
                        )

                        self.table.setCurrentCell(
                            previous_row,
                            previous_column
                        )

                        widget.setFocus()

                        return

        # ==========================================
        # GET ROW WIDGETS
        # ==========================================

        qty_widget = self.table.cellWidget(previous_row, 4)
        price_widget = self.table.cellWidget(previous_row, 6)
        amount_widget = self.table.cellWidget(previous_row, 7)
        disc_pct_widget = self.table.cellWidget(previous_row, 8)
        discount_widget = self.table.cellWidget(previous_row, 9)
        gross_widget = self.table.cellWidget(previous_row, 10)

        # ==========================================
        # CALCULATE VALUES
        # ==========================================

        try:

            qty = float(qty_widget.text().strip()) \
                if qty_widget and qty_widget.text().strip() else 0

            unit_price = float(price_widget.text().strip()) \
                if price_widget and price_widget.text().strip() else 0

            disc_pct = float(disc_pct_widget.text().strip()) \
                if disc_pct_widget and disc_pct_widget.text().strip() else 0

            amount = qty * unit_price

            discount = amount * (disc_pct / 100)

            gross_amount = amount - discount

            if amount_widget:
                amount_widget.setText(f"{amount:.2f}")

            if discount_widget:
                discount_widget.setText(f"{discount:.2f}")

            if gross_widget:
                gross_widget.setText(f"{gross_amount:.2f}")

        except ValueError:
            pass

        # ==========================================
        # UPDATE GRAND TOTAL
        # ==========================================

        grand_total = 0

        for row in range(self.table.rowCount()):

            gross_widget = self.table.cellWidget(row, 10)

            if gross_widget:

                try:
                    grand_total += float(
                        gross_widget.text().strip() or 0
                    )

                except ValueError:
                    pass

        # Change txt_total to your total field name
        if hasattr(self, "txt_total"):
            self.txt_total.setText(f"{grand_total:,.2f}")
    # ===== PRODUCT SELECT =====
    def product_selected(self, row, name):
        product_code = name.split("-")[0].strip()
    
        # Reverse lookup: Find the dictionary key (ID) matching the typed text value
        self.product_id = None
        for key, value in self.product_dict.items():
            if value.lower() == name.lower(): # Case-insensitive match
                self.product_id = key
                break
                
        if self.product_id is not None:
            print(f"{self.product_id}")
            # Proceed with your logic using self.product_id...
        else:
            print(f"Product 'Nothing' does not exist in dictionary.")


        # self.calculate_row(row)
    # ===== CALCULATE =====
    def eventFilter(self, obj, event):
        # If the user pressed enter or moved away from a line edit
        if event.type() == QEvent.Type.FocusOut:
            # Find which index holds this specific widget
            index = self.table.indexAt(obj.pos())
            if index.isValid():
                actual_row = index.row()
                self.calculate_row(actual_row) # Pass the correct integer row!
                
        return super().eventFilter(obj, event)

    
    def calculate_row(self, row):
        try:
            # 1. Safely retrieve and parse inputs with defaults
            qty_str = self.get_value(row, 4).replace(',', '').strip()
            price_str = self.get_value(row, 6).replace(',', '').strip()
            disc_str = self.get_value(row, 7).replace(',', '').strip()

            # Convert to float, fallback to 0.0 if string is empty
            qty = float(qty_str) if qty_str else 0.0
            price = float(price_str) if price_str else 0.0
            disc = float(disc_str) if disc_str else 0.0

            # 2. Perform math operations
            amount = qty * price
            discount = (disc / 100) * amount
            gross = amount - discount

            # 3. Block signals to prevent infinite calculation loops
            self.table.blockSignals(True)

            # 4. Update the table cells with formatted strings
            # 1. Create QLineEdit widgets
            amount_edit = QLineEdit(f"{amount:,.2f}")
            discount_edit = QLineEdit(f"{discount:,.2f}")
            gross_edit = QLineEdit(f"{gross:,.2f}")

            # 2. Make them read-only (so users can't override calculations)
            amount_edit.setReadOnly(True)
            discount_edit.setReadOnly(True)
            gross_edit.setReadOnly(True)

            # 3. Align text to the right for financial formatting
            amount_edit.setAlignment(Qt.AlignmentFlag.AlignRight)
            discount_edit.setAlignment(Qt.AlignmentFlag.AlignRight)
            gross_edit.setAlignment(Qt.AlignmentFlag.AlignRight)

            # 4. Optional styling: Give them a soft gray background to look "calculated"
            read_only_style = "background-color: #f0f0f0; border: none; padding-right: 5px;"
            amount_edit.setStyleSheet(read_only_style)
            discount_edit.setStyleSheet(read_only_style)
            gross_edit.setStyleSheet(read_only_style)

            # 5. Push widgets into the table instead of setItem
            self.table.setCellWidget(row, 7, amount_edit)
            self.table.setCellWidget(row, 9, discount_edit)
            self.table.setCellWidget(row, 10, gross_edit)

            # 5. Always unblock signals and refresh totals
            self.table.blockSignals(False)
            # self.update_total()

        except ValueError as e:
            # Unblock signals even if conversion fails to keep UI responsive
            self.table.blockSignals(False)
            print(f"Data conversion error in row {row}: {e}")
            setStyleSheet("border: 1px solid red; background-color: #FFCCCC;")
            
        except Exception as e:
            self.table.blockSignals(False)
            print(f"Unexpected error calculating row {row}: {e}")

    # ===== TOTAL =====
    def update_total(self):
        self.total = 0
        naira_words_conv = 0
        print("Hello")
        for row in range(self.table.rowCount()):
            try:
                clean_val = self.get_value(row, 10).replace(",", "")
                self.total += float(clean_val)
            except:
                pass

        self.total_label.setText(f"Total: {self.total:,.2f}")

    # ===== GET VALUE =====
    
    def get_value(self, row, col):
        widget = self.table.cellWidget(row, col)
        
        if widget:
            # Check for dropdown combos
            if isinstance(widget, QComboBox):
                return widget.currentText()
                
            # Check for text boxes
            if isinstance(widget, QLineEdit):
                return widget.text()
                
            # Check for checkable boxes
            if isinstance(widget, QCheckBox):
                return str(widget.isChecked())
                
            # Dynamic fallback for custom layout widgets
            if hasattr(widget, "text"):
                return widget.text()

        # Fallback to standard cells
        item = self.table.cellWidget(row, col)
        return item.text() if item else 0.0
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
        self.resize(60, 650)

        self.setStyleSheet("""
            QWidget {
                background-color: #eee;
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
        main_layout.setContentsMargins(230, 0, 230, 0)
        main_layout.setSpacing(0)

        # =========================
        # TOP ROW
        # =========================
        top_layout = QHBoxLayout()

        self.tabs = QTabWidget()

        # Main Tab
        self.main_tab = QWidget()

        # Other Tabs
        self.tabs.addTab(self.main_tab, "...")
        # self.tabs.addTab(QWidget(), "Additional Info")
        # self.tabs.addTab(QWidget(), "Additional Fields")
        # self.tabs.addTab(QWidget(), "Related")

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
        def add_invoiceitems(self, data):
            self.cursor.execute("""
            INSERT INTO purchaseinvoiceitems(
                purchaseinvoice_id, self.product_id, description, warehouse,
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
        self.resize(200, 650)
        self.setStyleSheet("background:#efefef;")
        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()
        self.build_ui()

    def build_ui(self):

        # ================= MAIN LAYOUT =================
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(5)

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
        title.setFixedHeight(35)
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
        save_btn.setFixedHeight(35)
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
         # 1. Compile form data while stripping trailing/leading whitespace out instantly
        data = {
            "Name": self.name_input.text().strip(),
            "Code": self.code_input.text().strip(),
            "Category": self.category_combo.currentText().strip(),
            "Type": self.type_combo.currentText().strip(),
            "Notes": self.notes_input.toPlainText().strip(),
            "Place": self.place_input.text().strip(),
            "Address": self.address_input.toPlainText().strip(),
            "Mobile": self.mobile_input.text().strip(),
            "Phone": self.phone_input.text().strip(),
        }

        # 2. Extract into tuple format safely (Removed redundant str() castings)
        values = (
            data["Name"],
            data["Code"],
            # If your dropdown is on a default select option, store it as None/NULL in SQL
            None if data["Category"] == "--None--" else data["Category"],
            None if data["Type"] == "--None--" else data["Type"],
            data["Notes"] or None, # Normalizes completely empty text areas to NULL
            data["Place"],
            data["Address"],
            data["Mobile"],
            data["Phone"]
        )

        # 3. Form Validation Block: Prevent empty name saves before hitting the database
        if not data["Name"] and ["Address"]:
            
            QMessageBox.warning(self, "Validation Error", "Supplier Name and Address is a mandatory field.")
            return
        else:
            self.add_supplier(values)
            QMessageBox.warning(self, "Data Successfully Updated")
            return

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




class PurchasesTable(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Associates Floor Status")
        self.resize(1100, 600)

        self.current_page = 1
        self.rows_per_page = 10
        

        self.setStyleSheet("""
            QWidget {
                font-family: Tahoma;
                font-size: 13px;
                background: #f9f9f9;
                color:#333;
            }

            QHeaderView::section {
                background: orange;
                border: 1px solid #B0B0B0;
                padding: 4px;
                font-weight: bold;
            }

            QTableWidget {
                gridline-color: #C0C0C0;
                selection-background-color: #8FD3FF;
                selection-color: black;
            }

            QLineEdit {
                padding: 5px;
                border: 1px solid gray;
            }

            QPushButton {
                padding: 5px 12px;
                min-width: 80px;
            }
        """)

        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()
        self.build_ui()
        self.load_data()
        self.load_page()

    def build_ui(self):

        main_layout = QVBoxLayout(self)

        # ===========================
        # SEARCH AREA
        # ===========================

        search_layout = QHBoxLayout()

        lbl_search = QLabel("Search:")

        self.txt_search = QLineEdit()
        self.txt_search.setPlaceholderText(
            "Search Name, Login ID, Contact, Workstation..."
        )

        self.btn_search = QPushButton("Search")
        self.btn_clear = QPushButton("Clear")

        search_layout.addWidget(lbl_search)
        search_layout.addWidget(self.txt_search)
        search_layout.addWidget(self.btn_search)
        search_layout.addWidget(self.btn_clear)

        main_layout.addLayout(search_layout)

        # ===========================
        # TABLE
        # ===========================


        self.table = QTableWidget()
        self.table.setAlternatingRowColors(False)

        headers = [
            "#",
            "SUPPLIER",
            "INVOICE NUMBER",
            "DATE",
            "AMOUNT"
        ]

        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)

        self.table.verticalHeader().hide()

        # self.table.horizontalHeader().setStretchLastSection(True)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Interactive
        )

        main_layout.addWidget(self.table)

        # ===========================
        # PAGINATION
        # ===========================
        

        page_layout = QHBoxLayout()

        # self.btn_first = QPushButton("<< First")
        # self.btn_prev = QPushButton("< Previous")

        self.lbl_page = QLabel("Page 1 of 1")
        self.lbl_page.setAlignment(Qt.AlignCenter)


        page_layout.addStretch(20)
        page_layout.addWidget(self.lbl_page)
        # page_layout.addStretch()

        self.btn_next = QPushButton("Next >")
        self.btn_prev = QPushButton("< Back")

        page_layout.addWidget(self.btn_prev)
        page_layout.addWidget(self.btn_next)

        main_layout.addLayout(page_layout)

        # ===========================
        # STATUS BAR
        # ===========================

        self.status_label = QLabel()

        self.status_label.setStyleSheet("""
            border-top:1px solid #B0B0B0;
            padding:5px;
            background:#F4F4F4;
        """)

        main_layout.addWidget(self.status_label)

        # ===========================
        # EVENTS
        # ===========================

        self.txt_search.textChanged.connect(
            self.search_records
        )

        self.btn_search.clicked.connect(
            self.search_records
        )

        self.btn_clear.clicked.connect(
            self.clear_search
        )

        # self.btn_first.clicked.connect(
        #     self.first_page
        # )

        self.btn_prev.clicked.connect(
            self.previous_page
        )

        self.btn_next.clicked.connect(
            self.next_page
        )

    def querydatabase(self):

        self.cursor.execute("""
        SELECT invoice.invoice_number,invoice.doc_date,invoice.supplier,invoiceitems.amount
        FROM invoice
        INNER JOIN invoiceitems ON invoice.id = invoiceitems.invoice_id
        
        """),
        return self.cursor.fetchall()

    # db_data = self.querydatabase()
    
    
    def load_data(self):
               # 1. Fetch your raw database records
        db_data = self.querydatabase()
        # print(db_data)

        # 2. Use a dictionary to group records and sum their amounts
        # Key format: (Description/Name, ID, Date)
        grouped_totals = {}
        
        for row in db_data:
            # Match your tuple indexes: 0=ID, 1=Date, 2=Description, 3=Amount
            item_id = row[0]
            date = row[1]
            description = row[2]
            amount = row[3]
            
            # Combine fields into a unique key to identify duplicates
            group_key = (description, item_id, date)
            
            # Add the amount to the existing total, or initialize it at 0.0
            if group_key not in grouped_totals:
                grouped_totals[group_key] = 0.0
            grouped_totals[group_key] += amount

        # 3. Rebuild self.data with a row counter and the correct grouped sums
        self.data = []
        for index, ((desc, item_id, date), total_amount) in enumerate(grouped_totals.items(), start=1):
            self.data.append([
                str(index),       # Serial/Row number (1, 2, 3...)
                f"{desc}",        # Description
                f"{item_id}",     # ID
                f"{date}",        # Date
                f"{total_amount}" # Correctly grouped and summed amount
            ])

        self.filtered_data = self.data[:]

        self.populate_table()

    def populate_table(self):

        self.table.setRowCount(len(self.filtered_data))

        for row, rowdata in enumerate(self.filtered_data):

            for col, value in enumerate(rowdata):

                item = QTableWidgetItem(value)

                if col == 0:
                    item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(row, col, item)

            if row % 2:

                for col in range(len(rowdata)):

                    item = self.table.item(row, col)

                    if item:
                        item.setBackground(
                            QColor("#CFEFFF")
                        )

        self.table.setColumnWidth(0, 50)
        self.table.setColumnWidth(1, 250)
        self.table.setColumnWidth(2, 150)
        self.table.setColumnWidth(3, 120)

    def load_page(self):

        total_rows = len(self.filtered_data)

        total_pages = max(
            1,
            (total_rows + self.rows_per_page - 1)
            // self.rows_per_page
        )

        start = (self.current_page - 1) * self.rows_per_page
        end = start + self.rows_per_page

        for row in range(self.table.rowCount()):

            if start <= row < end:
                self.table.setRowHidden(row, False)
            else:
                self.table.setRowHidden(row, True)

        self.lbl_page.setText(
            f"Page {self.current_page} of {total_pages}"
        )

        self.status_label.setText(
            f"{total_rows} of {len(self.data)} Found records"
        )

    def next_page(self):

        total_pages = max(
            1,
            (len(self.filtered_data) + self.rows_per_page - 1)
            // self.rows_per_page
        )

        if self.current_page < total_pages:
            self.current_page += 1
            self.load_page()

    def previous_page(self):

        if self.current_page > 1:
            self.current_page -= 1
            self.load_page()

    def first_page(self):

        self.current_page = 1
        self.load_page()

    def last_page(self):

        total_pages = max(
            1,
            (len(self.filtered_data) + self.rows_per_page - 1)
            // self.rows_per_page
        )

        self.current_page = total_pages
        self.load_page()

    def search_records(self):

        keyword = self.txt_search.text().strip().lower()

        if not keyword:

            self.filtered_data = self.data[:]

        else:

            self.filtered_data = [
                row for row in self.data
                if any(
                    keyword in str(col).lower()
                    for col in row
                )
            ]

        self.current_page = 1

        self.populate_table()
        self.load_page()

    def clear_search(self):

        self.txt_search.clear()


# =========================
# DASHBOARD UI (MODERN)
# =========================
class DashboardUI(QWidget):
    def __init__(self, open_tab_callback):
        super().__init__()

        self.open_tab = open_tab_callback

        self.setWindowTitle("Wizard Cloud Dashboard")
        self.setGeometry(0, 0, 800, 700)

        self.setStyleSheet("""
            QWidget {
                background: #f5f7fb;
                font-family: Segoe UI;
            }
        """)

        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()

        self.build_ui()

    # ================= BUILD UI =================
    def build_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 183)
        main_layout.setSpacing(0)

        # ================= TOP BAR =================
        top_bar = QFrame()
        top_bar.setFixedHeight(60)
        top_bar.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 orange, stop:1 orange);
            }
        """)

        top_layout = QHBoxLayout(top_bar)
        top_layout.setContentsMargins(0, 0, 0, 0)

        logo = QLabel("WIZARD CLOUD")
        logo.setStyleSheet("""
            color:white;
            font-size:16px;
            font-weight:bold;
            letter-spacing:2px;
        """)

        user = QLabel("JOSIAH | ERP SYSTEM")
        user.setStyleSheet("color:white; font-size:13px;")

        def icon_btn(text):
            btn = QPushButton(text)
            btn.setFixedSize(35, 35)
            btn.setCursor(Qt.PointingHandCursor)

            btn.setStyleSheet("""
                QPushButton {
                    background: rgba(255,255,255,0.08);
                    color: white;
                    border-radius: 21px;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background: rgba(255,255,255,0.2);
                }
            """)
            return btn

        cart = icon_btn("🛒")
        bell = icon_btn("🔔")
        user_icon = icon_btn("👤")

        cart.clicked.connect(lambda: self.top_clicked("Cart"))
        bell.clicked.connect(lambda: self.top_clicked("Notifications"))
        user_icon.clicked.connect(lambda: self.top_clicked("Profile"))

        top_layout.addWidget(logo)
        top_layout.addStretch()
        top_layout.addWidget(user)
        top_layout.addSpacing(10)
        top_layout.addWidget(cart)
        top_layout.addWidget(bell)
        top_layout.addWidget(user_icon)

        # ================= MODULE MAP =================
        self.modules = {
            "Product": ProductFormUI,
            "Supplier": SupplierForm,
            "Purchases": InvoiceUI,
            "Purchase_List":PurchasesTable
        }

        # ================= GRID =================
        grid = QGridLayout()
        grid.setSpacing(20)
        grid.setContentsMargins(40, 40, 40, 40)

        modules = [
            ("🛒", "Purchases"),
            ("👨‍💼", "Product"),
            ("🏦", "Supplier"),
            ("📈", "Purchase_List"),
            ("📈", "Sales"),
            ("🧾", "Reports"),
            ("💰", "Fixed Assets"),
            ("🧮", "Accounting"),
            ("🏠", "Warehouse"),
            ("📋", "Project"),
        ]

        row = col = 0

        for icon, name in modules:

            btn = QPushButton(f"{icon}\n{name}")
            btn.setFixedSize(170, 110)

            btn.setStyleSheet("""
                QPushButton {
                    background: white;
                    color: #111827;
                    border-radius: 14px;
                    font-size: 13px;
                    font-weight: 600;
                    border: 1px solid #e5e7eb;
                }
                QPushButton:hover {
                    background: #3b82f6;
                    color: white;
                    border: none;
                }
            """)

            btn.setCursor(Qt.PointingHandCursor)

            # open tab via callback
            btn.clicked.connect(
                lambda checked, n=name: self.open_tab(n)
            )

            grid.addWidget(btn, row, col)

            col += 1
            if col == 4:
                col = 0
                row += 1

        # ================= ADD UI =================
        main_layout.addWidget(top_bar)
        main_layout.addLayout(grid)

    # ================= TOP CLICK =================
    def top_clicked(self, name):
        QMessageBox.information(self, "Top Menu", f"{name} Clicked")


# =========================
# MAIN APP TEST
# =========================
class MainWindowUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ERP Main")
        # self.resize(1200, 700)

        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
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
                height: 25px;
                min-width: 130px;
                padding: 5px 15px;
                margin-right: 1px;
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

           
        """)
        self.open_tabs = {}

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.dashboard = DashboardUI(self.open_tab)

        self.tabs.addTab(self.dashboard, "Dashboard")

        layout.addWidget(self.tabs)

    def open_tab(self, name):

        if name in self.open_tabs:
            self.tabs.setCurrentWidget(self.open_tabs[name])
            return

        if name not in self.dashboard.modules:
            QMessageBox.information(self, "Module", "Not Found")
            return

        page = self.dashboard.modules[name]()

        self.tabs.addTab(page, name)
        self.tabs.setCurrentWidget(page)

        self.open_tabs[name] = page

    def close_tab(self, index):

        widget = self.tabs.widget(index)
        name = self.tabs.tabText(index)

        # prevent closing dashboard
        if name == "Dashboard":
            return

        self.tabs.removeTab(index)

        if name in self.open_tabs:
            del self.open_tabs[name]

        widget.deleteLater()




if __name__ == "__main__":
    # Enable crisp auto-scaling for high-resolution displays
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)

    # Clean, modern typography foundation
    app.setFont(QFont("Roboto", 11))
    
    # Fusion is highly customizable via Qt Style Sheets (QSS)
    app.setStyle('Fusion')

    window = MainWindowUI()
    window.showMaximized()

    sys.exit(app.exec_())