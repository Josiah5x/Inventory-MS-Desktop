import sys
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QComboBox,
    QLineEdit,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QListWidget,
    QListWidgetItem
)


class WarehouseTransferUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Warehouse Transfers")
        self.resize(1900, 750)

        self.setStyleSheet(self.styles())

        self.build_ui()

    def build_ui(self):

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # =====================================================
        # TOP HEADER
        # =====================================================
        top_frame = QFrame()
        top_frame.setFixedHeight(90)

        top_layout = QHBoxLayout(top_frame)
        top_layout.setContentsMargins(10, 10, 10, 10)

        # LEFT TITLE
        left_layout = QHBoxLayout()

        title = QLabel("WAREHOUSE TRANSFERS")
        title.setObjectName("title")

        rows_label = QLabel("10 Rows")
        rows_label.setObjectName("rowsLabel")

        left_layout.addWidget(title)
        left_layout.addSpacing(30)
        left_layout.addWidget(rows_label)

        top_layout.addLayout(left_layout)

        top_layout.addStretch()

        # CENTER COMBO
        transfer_combo = QComboBox()
        transfer_combo.addItems(["Transfers"])

        latest_combo = QComboBox()
        latest_combo.addItems(["Latest 10"])

        filter_combo = QComboBox()
        filter_combo.addItems(["All"])

        search_edit = QLineEdit()
        search_edit.setPlaceholderText("Search for")

        # ICONS
        icons_layout = QHBoxLayout()

        icons = ["☰", "⟳", "⬍", "⌕", "🖨", "⬇"]

        for icon in icons:
            btn = QPushButton(icon)
            btn.setFixedSize(35, 35)
            btn.setCursor(Qt.PointingHandCursor)
            icons_layout.addWidget(btn)

        top_layout.addWidget(transfer_combo)
        top_layout.addSpacing(20)
        top_layout.addWidget(latest_combo)
        top_layout.addWidget(filter_combo)
        top_layout.addWidget(search_edit)
        top_layout.addSpacing(10)
        top_layout.addLayout(icons_layout)

        main_layout.addWidget(top_frame)

        # =====================================================
        # BODY
        # =====================================================
        body_layout = QHBoxLayout()
        body_layout.setSpacing(0)

        # =====================================================
        # LEFT SIDEBAR
        # =====================================================
        sidebar = QFrame()
        sidebar.setFixedWidth(310)
        sidebar.setObjectName("sidebar")

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(25, 20, 20, 20)

        transfer_label = QLabel("📂  Transfers")
        transfer_label.setObjectName("transferMenu")

        sidebar_layout.addWidget(transfer_label)
        sidebar_layout.addSpacing(30)

        # NOT DELIVERED
        nd_layout = QHBoxLayout()

        nd_label = QLabel("○ Not Delivered")
        nd_count = QLabel("814")

        nd_layout.addWidget(nd_label)
        nd_layout.addStretch()
        nd_layout.addWidget(nd_count)

        sidebar_layout.addLayout(nd_layout)
        sidebar_layout.addSpacing(25)

        # NOT RECEIVED
        nr_layout = QHBoxLayout()

        nr_label = QLabel("○ Not Received")
        nr_count = QLabel("241")

        nr_layout.addWidget(nr_label)
        nr_layout.addStretch()
        nr_layout.addWidget(nr_count)

        sidebar_layout.addLayout(nr_layout)

        sidebar_layout.addStretch()

        body_layout.addWidget(sidebar)

        # =====================================================
        # TABLE AREA
        # =====================================================
        table_frame = QFrame()

        table_layout = QVBoxLayout(table_frame)
        table_layout.setContentsMargins(0, 0, 0, 0)

        self.table = QTableWidget()
        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "Transfer No.",
            "Date",
            "From Warehouse",
            "To Warehouse"
        ])

        self.table.horizontalHeader().setStretchLastSection(True)

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.table.verticalHeader().setVisible(False)

        self.table.setShowGrid(False)

        self.table.setSelectionBehavior(QTableWidget.SelectRows)

        self.table.setEditTriggers(QTableWidget.NoEditTriggers)

        self.table.setRowCount(10)

        data = [
            ["WT/2026/3887", "21/04/2026", "Adamawa Store", ""],
            ["WT/2026/3886", "16/04/2026", "Owerri Store", ""],
            ["WT/2026/3885", "16/04/2026", "Owerri Store", ""],
            ["WT/2026/3884", "20/04/2026", "Adamawa Store", ""],
            ["WT/2026/3883", "18/04/2026", "Adamawa Store", ""],
            ["WT/2026/3882", "16/04/2026", "Owerri Store", ""],
            ["WT/2026/3881", "16/04/2026", "Adamawa Store", ""],
            ["WT/2026/3880", "16/04/2026", "Adamawa Store", ""],
            ["WT/2026/3879", "15/04/2026", "Adamawa Store", ""],
            ["WT/2026/3878", "14/05/2026", "Kuje Store", ""],
        ]

        for row, items in enumerate(data):
            for col, value in enumerate(items):
                item = QTableWidgetItem(value)
                self.table.setItem(row, col, item)

        self.table.setColumnWidth(0, 400)

        table_layout.addWidget(self.table)

        # ADD BUTTON
        add_btn = QPushButton("+")
        add_btn.setObjectName("addButton")
        add_btn.setFixedSize(36, 36)

        table_layout.addWidget(add_btn, alignment=Qt.AlignTop | Qt.AlignLeft)

        body_layout.addWidget(table_frame)

        main_layout.addLayout(body_layout)

    def styles(self):
        return """
        QWidget{
            background:#f5f5f5;
            font-family:Segoe UI;
            font-size:14px;
        }

        #title{
            font-size:22px;
            font-weight:bold;
            color:#1f4d5e;
        }

        #rowsLabel{
            color:#333;
            font-size:14px;
        }

        QComboBox{
            background:white;
            border:1px solid #cfcfcf;
            border-radius:4px;
            padding:6px 12px;
            min-width:120px;
            height:30px;
        }

        QLineEdit{
            background:white;
            border:1px solid #cfcfcf;
            border-radius:4px;
            padding:6px 10px;
            min-width:220px;
            height:30px;
        }

        QPushButton{
            background:transparent;
            border:none;
            font-size:20px;
            color:#1f4d5e;
        }

        QPushButton:hover{
            color:#0d6efd;
        }

        #sidebar{
            background:#d8e6f3;
            border-right:1px solid #c9c9c9;
        }

        #transferMenu{
            font-size:18px;
            color:#1e73d8;
        }

        QTableWidget{
            background:white;
            border:none;
            gridline-color:#e0e0e0;
            font-size:15px;
        }

        QHeaderView::section{
            background:white;
            border:none;
            border-bottom:1px solid #dcdcdc;
            padding:12px;
            font-weight:bold;
            font-size:15px;
        }

        QTableWidget::item{
            border-bottom:1px solid #ebebeb;
            padding-left:10px;
            height:45px;
        }

        QTableWidget::item:selected{
            background:#e8f2ff;
            color:black;
        }

        #addButton{
            background:#2dbd2d;
            color:white;
            border-radius:18px;
            font-size:24px;
            font-weight:bold;
        }

        #addButton:hover{
            background:#22a522;
        }
        """


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = WarehouseTransferUI()
    window.showMaximized()

    sys.exit(app.exec_())