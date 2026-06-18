import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QLabel,
    QLineEdit,
    QPushButton,
    QHeaderView
)
import sqlite3


class FloorStatus(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Associates Floor Status")
        self.resize(1100, 600)

        self.current_page = 1
        self.rows_per_page = 10

        self.setStyleSheet("""
            QWidget {
                font-family: Tahoma;
                font-size: 11px;
                background: white;
            }

            QHeaderView::section {
                background: #E6E6E6;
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

        self.build_ui()
        self.load_data()
        self.load_page()
        self.conn = sqlite3.connect("wizardcloud_erp.db")
        self.cursor = self.conn.cursor()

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
            "Name",
            "Grade",
            "Login ID",
            "Contact",
            "Availability",
            "Workstation",
            "Seat Num"
        ]

        self.table.setColumnCount(len(headers))
        self.table.setHorizontalHeaderLabels(headers)

        self.table.verticalHeader().hide()

        self.table.horizontalHeader().setStretchLastSection(True)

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
        SELECT 
        invoice.invoice_number,
        invoice.doc_date,
        invoice.supplier,
        FROM invoice
        INNER JOIN invoiceitems  ON invoice.id = invoiceitems.invoice_id
        GROUP BY invoice.id
        ORDER BY invoice.doc_date DESC;
                """),

    def load_data(self):

        self.data = []

        for i in range(1, 50):

            self.data.append([
                str(i),
                f"Employee {i}",
                "L" if i % 2 else "NA",
                f"P{i}",
                f"080{1000000+i}",
                "Online" if i % 3 == 0 else "Offline",
                f"3DC{i}",
                f"A{3000+i}"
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
        self.table.setColumnWidth(2, 80)
        self.table.setColumnWidth(3, 120)
        self.table.setColumnWidth(4, 140)
        self.table.setColumnWidth(5, 120)
        self.table.setColumnWidth(6, 130)
        self.table.setColumnWidth(7, 100)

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


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = FloorStatus()
    window.show()

    sys.exit(app.exec_())