import sys
from collections import defaultdict
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget

# 1. Input dataset
data = [
    ('1427', '02/06/2026', 'ADM', 24000.0), 
    ('1427', '02/06/2026', 'ADM', 480000.0), 
    ('1428', '17/06/2026', 'Gidikon Enterprises', 100000.0), 
    ('1428', '17/06/2026', 'Gidikon Enterprises', 24000.0)
]

# 2. Process and group data using a dictionary
grouped_data = defaultdict(float)
metadata = {}

for id_num, date, desc, amount in data:
    key = (id_num, date, desc)
    grouped_data[key] += amount

# 3. Create the GUI Application
class LedgerWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Grouped Ledger Summary")
        self.resize(500, 250)

        # Initialize QTableWidget
        self.table_widget = QTableWidget()
        self.table_widget.setColumnCount(4)
        self.table_widget.setHorizontalHeaderLabels(['ID', 'Date', 'Description', 'Amount'])
        self.table_widget.setRowCount(len(grouped_data))

        # Populate rows with grouped data
        for row_idx, ((id_num, date, desc), total_amount) in enumerate(grouped_data.items()):
            self.table_widget.setItem(row_idx, 0, QTableWidgetItem(id_num))
            self.table_widget.setItem(row_idx, 1, QTableWidgetItem(date))
            self.table_widget.setItem(row_idx, 2, QTableWidgetItem(desc))
            self.table_widget.setItem(row_idx, 3, QTableWidgetItem(f"{total_amount:,.1f}"))

        # Stretch columns to fit window
        self.table_widget.horizontalHeader().setStretchLastSection(True)

        # Layout setup
        layout = QVBoxLayout()
        layout.addWidget(self.table_widget)
        
        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LedgerWindow()
    window.show()
    sys.exit(app.exec())
