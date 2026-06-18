import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton,
    QVBoxLayout, QTabWidget, QLabel,
    QGridLayout, QMainWindow
)


# =========================
# MODULE PAGES
# =========================
class ProductUI(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Product Module"))


class SalesUI(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Sales Module"))


class SupplierUI(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Supplier Module"))


# =========================
# DASHBOARD (INSIDE TAB)
# =========================
class Dashboard(QWidget):
    def __init__(self, open_tab_func):
        super().__init__()

        self.open_tab = open_tab_func  # reference to MainWindow function

        layout = QGridLayout(self)

        modules = [
            ("Product", ProductUI),
            ("Sales", SalesUI),
            ("Supplier", SupplierUI),
        ]

        row = col = 0

        for name, cls in modules:
            btn = QPushButton(name)

            btn.clicked.connect(
                lambda checked, n=name, c=cls: self.open_tab(n, c)
            )

            layout.addWidget(btn, row, col)

            col += 1
            if col == 3:
                col = 0
                row += 1


# =========================
# MAIN WINDOW (HOLDS TABS)
# =========================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ERP System")
        self.resize(1000, 600)

        self.open_tabs = {}

        # central widget
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QVBoxLayout(central)

        # ================= TAB WIDGET =================
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)

        # ================= DASHBOARD TAB =================
        self.dashboard = Dashboard(self.open_tab)

        self.tabs.addTab(self.dashboard, "Dashboard")

        main_layout.addWidget(self.tabs)

    # ================= OPEN TAB =================
    def open_tab(self, name, cls):

        # if already open → switch
        if name in self.open_tabs:
            self.tabs.setCurrentWidget(self.open_tabs[name])
            return

        # create page
        page = cls()

        # add to tabs
        self.tabs.addTab(page, name)
        self.tabs.setCurrentWidget(page)

        self.open_tabs[name] = page

    # ================= CLOSE TAB =================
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


# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())