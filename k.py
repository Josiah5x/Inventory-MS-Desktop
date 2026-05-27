# PyQt5 Inventory Product & Stock Form

import sys
import sqlite3
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit,
    QComboBox, QDoubleSpinBox, QVBoxLayout, QHBoxLayout,
    QGridLayout, QMessageBox, QFrame, QTableWidget,
    QTableWidgetItem, QHeaderView, QSpinBox
)


class InventoryDB:
    def __init__(self):
        self.conn = sqlite3.connect("inventory.db")
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute("PRAGMA foreign_keys = ON")

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT UNIQUE NOT NULL
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS warehouses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            warehouse_name TEXT UNIQUE NOT NULL
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sku TEXT UNIQUE NOT NULL,
            product_name TEXT NOT NULL,
            category_id INTEGER,
            barcode TEXT,
            cost_price REAL DEFAULT 0,
            selling_price REAL DEFAULT 0,
            reorder_level REAL DEFAULT 0,
            unit TEXT,
            status TEXT DEFAULT 'active',
            FOREIGN KEY(category_id) REFERENCES categories(id)
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            warehouse_id INTEGER NOT NULL,
            quantity REAL DEFAULT 0,
            batch_no TEXT,
            expiry_date TEXT,
            FOREIGN KEY(product_id) REFERENCES products(id),
            FOREIGN KEY(warehouse_id) REFERENCES warehouses(id)
        )
        """)

        self.conn.commit()

        # Default values
        self.cursor.execute("INSERT OR IGNORE INTO categories(category_name) VALUES ('General')")
        self.cursor.execute("INSERT OR IGNORE INTO warehouses(warehouse_name) VALUES ('Main Store')")
        self.conn.commit()

    def get_categories(self):
        self.cursor.execute("SELECT id, category_name FROM categories")
        return self.cursor.fetchall()

    def get_warehouses(self):
        self.cursor.execute("SELECT id, warehouse_name FROM warehouses")
        return self.cursor.fetchall()

    def add_product(self, data):
        self.cursor.execute("""
        INSERT INTO products(
            sku, product_name, category_id, barcode,
            cost_price, selling_price, reorder_level,
            unit, status
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)

        self.conn.commit()
        return self.cursor.lastrowid

    def add_stock(self, data):
        self.cursor.execute("""
        INSERT INTO stock(
            product_id, warehouse_id, quantity,
            batch_no, expiry_date
        ) VALUES (?, ?, ?, ?, ?)
        """, data)

        self.conn.commit()

    def get_products(self):
        self.cursor.execute("""
        SELECT
            products.id,
            products.sku,
            products.product_name,
            categories.category_name,
            products.selling_price,
            products.unit,
            products.status
        FROM products
        LEFT JOIN categories ON categories.id = products.category_id
        ORDER BY products.id DESC
        """)

        return self.cursor.fetchall()


class InventoryForm(QWidget):
    def __init__(self):
        super().__init__()

        self.db = InventoryDB()

        self.setWindowTitle("Inventory Product Form")
        self.resize(1200, 700)

        self.setStyleSheet("""
            QWidget {
                background-color: #f4f6f9;
                font-size: 14px;
            }

            QLabel {
                font-weight: bold;
                color: #333;
            }

            QLineEdit, QComboBox, QDoubleSpinBox, QSpinBox {
                padding: 8px;
                border: 1px solid #ccc;
                border-radius: 6px;
                background: white;
                min-height: 35px;
            }

            QPushButton {
                background-color: #1e88e5;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 8px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #1565c0;
            }

            QFrame {
                background: white;
                border-radius: 12px;
            }

            QTableWidget {
                background: white;
                border: none;
                gridline-color: #ddd;
            }
        """)

        self.build_ui()
        self.load_products()

    def build_ui(self):
        main_layout = QHBoxLayout(self)

        # ================= LEFT FORM =================
        form_frame = QFrame()
        form_layout = QVBoxLayout(form_frame)

        title = QLabel("Add Product")
        title.setFont(QFont("Arial", 18, QFont.Bold))

        form_layout.addWidget(title)

        grid = QGridLayout()

        self.sku_input = QLineEdit()
        self.name_input = QLineEdit()
        self.barcode_input = QLineEdit()

        self.category_combo = QComboBox()
        self.load_categories()

        self.cost_input = QDoubleSpinBox()
        self.cost_input.setMaximum(999999999)

        self.sell_input = QDoubleSpinBox()
        self.sell_input.setMaximum(999999999)

        self.reorder_input = QDoubleSpinBox()
        self.reorder_input.setMaximum(999999)

        self.unit_combo = QComboBox()
        self.unit_combo.addItems([
            "PCS", "BOX", "PACK", "KG", "LITRE"
        ])

        self.status_combo = QComboBox()
        self.status_combo.addItems(["active", "inactive"])

        self.warehouse_combo = QComboBox()
        self.load_warehouses()

        self.quantity_input = QSpinBox()
        self.quantity_input.setMaximum(999999)

        self.batch_input = QLineEdit()
        self.expiry_input = QLineEdit()
        self.expiry_input.setPlaceholderText("YYYY-MM-DD")

        fields = [
            ("SKU", self.sku_input),
            ("Product Name", self.name_input),
            ("Barcode", self.barcode_input),
            ("Category", self.category_combo),
            ("Cost Price", self.cost_input),
            ("Selling Price", self.sell_input),
            ("Reorder Level", self.reorder_input),
            ("Unit", self.unit_combo),
            ("Status", self.status_combo),
            ("Warehouse", self.warehouse_combo),
            ("Opening Quantity", self.quantity_input),
            ("Batch No", self.batch_input),
            ("Expiry Date", self.expiry_input),
        ]

        row = 0
        for label, widget in fields:
            grid.addWidget(QLabel(label), row, 0)
            grid.addWidget(widget, row, 1)
            row += 1

        form_layout.addLayout(grid)

        self.save_btn = QPushButton("Save Product")
        self.save_btn.clicked.connect(self.save_product)

        form_layout.addWidget(self.save_btn)
        form_layout.addStretch()

        # ================= RIGHT TABLE =================
        table_frame = QFrame()
        table_layout = QVBoxLayout(table_frame)

        table_title = QLabel("Products List")
        table_title.setFont(QFont("Arial", 18, QFont.Bold))

        table_layout.addWidget(table_title)

        self.table = QTableWidget()
        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "SKU",
            "Product",
            "Category",
            "Selling Price",
            "Unit",
            "Status"
        ])

        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)

        table_layout.addWidget(self.table)

        # ================= ADD TO MAIN =================
        main_layout.addWidget(form_frame, 1)
        main_layout.addWidget(table_frame, 2)

    def load_categories(self):
        self.category_combo.clear()

        categories = self.db.get_categories()

        for category in categories:
            self.category_combo.addItem(category[1], category[0])

    def load_warehouses(self):
        self.warehouse_combo.clear()

        warehouses = self.db.get_warehouses()

        for warehouse in warehouses:
            self.warehouse_combo.addItem(warehouse[1], warehouse[0])

    def save_product(self):
        sku = self.sku_input.text().strip()
        name = self.name_input.text().strip()

        if not sku or not name:
            QMessageBox.warning(self, "Validation", "SKU and Product Name are required")
            return

        try:
            product_data = (
                sku,
                name,
                self.category_combo.currentData(),
                self.barcode_input.text(),
                self.cost_input.value(),
                self.sell_input.value(),
                self.reorder_input.value(),
                self.unit_combo.currentText(),
                self.status_combo.currentText()
            )

            product_id = self.db.add_product(product_data)

            stock_data = (
                product_id,
                self.warehouse_combo.currentData(),
                self.quantity_input.value(),
                self.batch_input.text(),
                self.expiry_input.text()
            )

            self.db.add_stock(stock_data)

            QMessageBox.information(self, "Success", "Product saved successfully")

            self.clear_form()
            self.load_products()

        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "SKU already exists")

        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def clear_form(self):
        self.sku_input.clear()
        self.name_input.clear()
        self.barcode_input.clear()
        self.cost_input.setValue(0)
        self.sell_input.setValue(0)
        self.reorder_input.setValue(0)
        self.quantity_input.setValue(0)
        self.batch_input.clear()
        self.expiry_input.clear()

    def load_products(self):
        data = self.db.get_products()

        self.table.setRowCount(len(data))

        for row_index, row_data in enumerate(data):
            for col_index, value in enumerate(row_data):
                item = QTableWidgetItem(str(value))
                item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(row_index, col_index, item)


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = InventoryForm()
    window.show()

    sys.exit(app.exec_())
