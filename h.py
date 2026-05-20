# PyQt5 Purchase Invoice Page
import sys
import sqlite3
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QTextEdit, QVBoxLayout, QHBoxLayout, QGridLayout,
    QTableWidget, QTableWidgetItem, QHeaderView,
    QMessageBox, QComboBox, QFrame
)


class PurchaseInvoicePage(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Purchase Invoice")
        self.resize(1400, 800)

        self.conn = sqlite3.connect("store.db")
        self.cursor = self.conn.cursor()

        self.create_tables()
        self.setup_ui()
        self.load_products()
        self.load_suppliers()

    # ======================================
    # DATABASE TABLES
    # ======================================
    def create_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Suppliers (
            supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_name TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT,
            cost_price REAL,
            selling_price REAL
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Purchases (
            purchase_id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_no TEXT,
            supplier TEXT,
            subtotal REAL,
            discount REAL,
            total REAL,
            note TEXT
        )
        """)

        self.conn.commit()

    # ======================================
    # UI
    # ======================================
    def setup_ui(self):
        self.setStyleSheet(self.styles())

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # ======================================
        # HEADER
        # ======================================
        title = QLabel("Purchase Invoice")
        title.setObjectName("title")
        main_layout.addWidget(title)

        # ======================================
        # TOP FORM
        # ======================================
        top_frame = QFrame()
        top_layout = QGridLayout(top_frame)

        self.invoice_no = QLineEdit()
        self.supplier_combo = QComboBox()
        self.note = QTextEdit()

        self.invoice_no.setPlaceholderText("Invoice Number")
        self.note.setPlaceholderText("Purchase Note")

        top_layout.addWidget(QLabel("Invoice No"), 0, 0)
        top_layout.addWidget(self.invoice_no, 0, 1)

        top_layout.addWidget(QLabel("Supplier"), 0, 2)
        top_layout.addWidget(self.supplier_combo, 0, 3)

        top_layout.addWidget(QLabel("Note"), 1, 0)
        top_layout.addWidget(self.note, 1, 1, 1, 3)

        main_layout.addWidget(top_frame)

        # ======================================
        # TABLE
        # ======================================
        self.table = QTableWidget()
        self.table.setColumnCount(6)

        self.table.setHorizontalHeaderLabels([
            "Product",
            "Qty",
            "Cost Price",
            "Selling Price",
            "Amount",
            "Remove"
        ])

        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        main_layout.addWidget(self.table)

        # ======================================
        # BUTTONS
        # ======================================
        btn_layout = QHBoxLayout()

        self.add_row_btn = QPushButton("Add Product")
        self.save_btn = QPushButton("Save Invoice")
        self.clear_btn = QPushButton("Clear")

        self.add_row_btn.clicked.connect(self.add_row)
        self.save_btn.clicked.connect(self.save_invoice)
        self.clear_btn.clicked.connect(self.clear_invoice)

        btn_layout.addWidget(self.add_row_btn)
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.clear_btn)
        btn_layout.addStretch()

        main_layout.addLayout(btn_layout)

        # ======================================
        # TOTAL SECTION
        # ======================================
        total_layout = QGridLayout()

        self.subtotal_input = QLineEdit("0")
        self.discount_input = QLineEdit("0")
        self.total_input = QLineEdit("0")

        self.total_input.setReadOnly(True)

        self.discount_input.textChanged.connect(self.calculate_total)

        total_layout.addWidget(QLabel("Subtotal"), 0, 0)
        total_layout.addWidget(self.subtotal_input, 0, 1)

        total_layout.addWidget(QLabel("Discount"), 1, 0)
        total_layout.addWidget(self.discount_input, 1, 1)

        total_layout.addWidget(QLabel("Grand Total"), 2, 0)
        total_layout.addWidget(self.total_input, 2, 1)

        main_layout.addLayout(total_layout)

    # ======================================
    # LOAD PRODUCTS
    # ======================================
    def load_products(self):
        self.products = []

        self.cursor.execute("SELECT product_name FROM Products")
        rows = self.cursor.fetchall()

        for row in rows:
            self.products.append(row[0])

    # ======================================
    # LOAD SUPPLIERS
    # ======================================
    def load_suppliers(self):
        self.supplier_combo.clear()

        self.cursor.execute("SELECT supplier_name FROM Suppliers")
        rows = self.cursor.fetchall()

        for row in rows:
            self.supplier_combo.addItem(row[0])

    # ======================================
    # ADD ROW
    # ======================================
    def add_row(self):
        row = self.table.rowCount()
        self.table.insertRow(row)

        product_combo = QComboBox()
        product_combo.addItems(self.products)

        qty = QLineEdit()
        cost = QLineEdit()
        selling = QLineEdit()
        amount = QLineEdit()

        amount.setReadOnly(True)

        remove_btn = QPushButton("X")

        qty.textChanged.connect(
            lambda: self.calculate_row(row)
        )

        cost.textChanged.connect(
            lambda: self.calculate_row(row)
        )

        remove_btn.clicked.connect(
            lambda: self.remove_row(row)
        )

        self.table.setCellWidget(row, 0, product_combo)
        self.table.setCellWidget(row, 1, qty)
        self.table.setCellWidget(row, 2, cost)
        self.table.setCellWidget(row, 3, selling)
        self.table.setCellWidget(row, 4, amount)
        self.table.setCellWidget(row, 5, remove_btn)

    # ======================================
    # CALCULATE ROW
    # ======================================
    def calculate_row(self, row):
        try:
            qty = float(self.table.cellWidget(row, 1).text() or 0)
            cost = float(self.table.cellWidget(row, 2).text() or 0)

            amount = qty * cost

            self.table.cellWidget(row, 4).setText(f"{amount:.2f}")

            self.calculate_total()

        except:
            pass

    # ======================================
    # CALCULATE TOTAL
    # ======================================
    def calculate_total(self):
        subtotal = 0

        for row in range(self.table.rowCount()):
            try:
                amount = float(self.table.cellWidget(row, 4).text() or 0)
                subtotal += amount
            except:
                pass

        discount = float(self.discount_input.text() or 0)

        total = subtotal - discount

        self.subtotal_input.setText(f"{subtotal:.2f}")
        self.total_input.setText(f"{total:.2f}")

    # ======================================
    # REMOVE ROW
    # ======================================
    def remove_row(self, row):
        self.table.removeRow(row)
        self.calculate_total()

    # ======================================
    # SAVE INVOICE
    # ======================================
    def save_invoice(self):
        invoice = self.invoice_no.text()
        supplier = self.supplier_combo.currentText()
        subtotal = self.subtotal_input.text()
        discount = self.discount_input.text()
        total = self.total_input.text()
        note = self.note.toPlainText()

        self.cursor.execute("""
        INSERT INTO Purchases (
            invoice_no,
            supplier,
            subtotal,
            discount,
            total,
            note
        ) VALUES (?, ?, ?, ?, ?, ?)
        """, (
            invoice,
            supplier,
            subtotal,
            discount,
            total,
            note
        ))

        self.conn.commit()

        QMessageBox.information(self, "Success", "Purchase invoice saved successfully")

        self.clear_invoice()

    # ======================================
    # CLEAR INVOICE
    # ======================================
    def clear_invoice(self):
        self.invoice_no.clear()
        self.note.clear()
        self.discount_input.setText("0")
        self.subtotal_input.setText("0")
        self.total_input.setText("0")
        self.table.setRowCount(0)

    # ======================================
    # STYLES
    # ======================================
    def styles(self):
        return """
        QWidget {
            background: #f5f7fb;
            font-family: Segoe UI;
            font-size: 14px;
        }

        QLabel {
            font-weight: bold;
            color: #222;
        }

        #title {
            font-size: 28px;
            color: #1f2937;
            padding-bottom: 10px;
        }

        QFrame {
            background: white;
            border-radius: 15px;
            padding: 15px;
        }

        QLineEdit,
        QTextEdit,
        QComboBox {
            background: white;
            border: 1px solid #d1d5db;
            border-radius: 10px;
            padding: 10px;
            min-height: 18px;
        }

        QPushButton {
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 10px;
            padding: 12px 20px;
            font-weight: bold;
        }

        QPushButton:hover {
            background: #1d4ed8;
        }

        QTableWidget {
            background: white;
            border-radius: 12px;
            border: none;
            gridline-color: #e5e7eb;
        }

        QHeaderView::section {
            background: #2563eb;
            color: white;
            border: none;
            padding: 10px;
            font-weight: bold;
        }
        """


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = PurchaseInvoicePage()
    window.show()

    sys.exit(app.exec_())
