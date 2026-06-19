import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import *

class DateLineEdit(QLineEdit):
    def __init__(self):
        super().__init__()
        self.setPlaceholderText("DD/MM/YYYY")

class InvoiceUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_year = "2026"
        self.setWindowTitle("Responsive InvoiceUI")
        self.resize(1400, 900)
        self.build_ui()

    def build_ui(self):
        root = QVBoxLayout(self)

        tabs = QTabWidget()
        invoice_tab = QWidget()
        tabs.addTab(invoice_tab, "Invoice")
        tabs.addTab(QWidget(), "Additional Info")
        root.addWidget(tabs)

        content_layout = QVBoxLayout(invoice_tab)

        frame1 = QFrame()
        frame_layout = QHBoxLayout(frame1)
        frame_layout.setContentsMargins(10,10,10,10)

        # Left
        left = QWidget()
        left_layout = QFormLayout(left)

        invoice_box = QWidget()
        invoice_row = QHBoxLayout(invoice_box)
        self.invoice_code = QLineEdit("PU")
        self.invoice_year = QLineEdit(self.current_year)
        self.invoice_number = QLineEdit()
        invoice_row.addWidget(self.invoice_code)
        invoice_row.addWidget(self.invoice_year)
        invoice_row.addWidget(self.invoice_number)

        self.doc_date = DateLineEdit()
        self.supplier = QComboBox()
        self.supplier.addItem("--None--")
        self.project = QLineEdit()
        self.address = QTextEdit()

        left_layout.addRow("Invoice", invoice_box)
        left_layout.addRow("Date *", self.doc_date)
        left_layout.addRow("Supplier *", self.supplier)
        left_layout.addRow("Address *", self.address)
        left_layout.addRow("Project", self.project)

        # Middle
        middle = QWidget()
        middle_layout = QFormLayout(middle)

        self.supplier_invoice = QLineEdit()
        self.currency = QComboBox()
        self.currency.addItems(["--None--","NGN","USD","EUR"])
        self.credits_fercility = QComboBox()
        self.credits_fercility.addItems(["--None--","CASH","CREDIT","30 Days"])

        middle_layout.addRow("Supplier Invoice", self.supplier_invoice)
        middle_layout.addRow("Currency *", self.currency)
        middle_layout.addRow("Credit Facility *", self.credits_fercility)

        # Summary
        summary = QFrame()
        summary.setStyleSheet("QFrame{background:#dfeaf4;border-radius:10px;}")
        summary_layout = QVBoxLayout(summary)

        summary_layout.addWidget(QLabel("Amount: 0.00"))
        summary_layout.addWidget(QLabel("Discount"))
        self.discount_input = QLineEdit("0.00")
        summary_layout.addWidget(self.discount_input)
        summary_layout.addWidget(QLabel("VAT"))
        summary_layout.addWidget(QLabel("NGN 0.00"))
        summary_layout.addWidget(QLabel("Unpaid 0.00"))

        frame_layout.addWidget(left, 5)
        frame_layout.addWidget(middle, 3)
        frame_layout.addWidget(summary, 2)

        content_layout.addWidget(frame1)

        self.table = QTableWidget(10, 11)
        self.table.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        content_layout.addWidget(self.table)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = InvoiceUI()
    w.show()
    sys.exit(app.exec_())
