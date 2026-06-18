import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QAbstractItemView

class FlatTableApp(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        
    def init_ui(self):
        self.setWindowTitle("Minimalist Form Design")
        self.resize(380, 200)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Build a 3-row, 2-column minimalist table
        self.table_widget = QTableWidget(3, 2)
        
        # --- Apply the LineEdit styling configurations ---
        self.table_widget.horizontalHeader().setVisible(False)
        self.table_widget.verticalHeader().setVisible(False)
        self.table_widget.setShowGrid(False)
        self.table_widget.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table_widget.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table_widget.horizontalHeader().setStretchLastSection(True)
        
        self.table_widget.setStyleSheet("""
            QTableWidget {
                background-color: white;
                border: 1px solid #BDC3C7;
                border-radius: 4px;
            }
        """)
        
        # Populate with mockup invoice item details
        items = [
            ("PU-2026-1422", "Warehouse Alpha"),
            ("PU-2026-1423", "Warehouse Beta"),
            ("PU-2026-1424", "Main Showroom")
        ]
        
        for row, (inv, wh) in enumerate(items):
            self.table_widget.setItem(row, 0, QTableWidgetItem(inv))
            self.table_widget.setItem(row, 1, QTableWidgetItem(wh))
            
        layout.addWidget(self.table_widget)
        self.setLayout(layout)
        self.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = FlatTableApp()
    sys.exit(app.exec_())
