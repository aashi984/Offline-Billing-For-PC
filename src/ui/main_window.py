# src/ui/main_window.py
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
    QTabWidget, QComboBox, QSpinBox, QLabel, QHBoxLayout
)
from ..services.product_service import get_all_products, create_product
from ..db import SessionLocal
from .dialogs import ProductDialog


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Billing Solution")
        self.setGeometry(100, 100, 900, 600)

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        # Create tabs
        self.products_tab = QWidget()
        self.billing_tab = QWidget()
        self.invoices_tab = QWidget()
        self.reports_tab = QWidget()
        self.settings_tab = QWidget()

        # Add tabs to the widget
        self.tabs.addTab(self.products_tab, "Products")
        self.tabs.addTab(self.billing_tab, "Billing")
        self.tabs.addTab(self.invoices_tab, "Invoices")
        self.tabs.addTab(self.reports_tab, "Reports")
        self.tabs.addTab(self.settings_tab, "Settings")

        # Prepare attributes used across methods
        self.products_for_billing = []
        self.current_bill = []

        # Setup UI for each tab
        self.setup_products_tab()
        self.setup_billing_tab()
        self.setup_invoices_tab()
        self.setup_reports_tab()
        self.setup_settings_tab()

    # =====================
    # PRODUCTS TAB
    # =====================
    def setup_products_tab(self):
        layout = QVBoxLayout()
        self.product_table = QTableWidget()
        self.product_table.setColumnCount(4)
        self.product_table.setHorizontalHeaderLabels(["ID", "SKU", "Name", "Price"])
        layout.addWidget(self.product_table)

        btn_add = QPushButton("Add Product")
        btn_add.clicked.connect(self.add_product)
        layout.addWidget(btn_add)

        self.products_tab.setLayout(layout)
        self.load_products()

    # =====================
    # BILLING TAB
    # =====================
    def setup_billing_tab(self):
        layout = QVBoxLayout()

        # Product selection area
        product_layout = QHBoxLayout()
        self.product_dropdown = QComboBox()
        self.qty_input = QSpinBox()
        self.qty_input.setMinimum(1)
        self.qty_input.setValue(1)
        btn_add_item = QPushButton("Add to Bill")
        btn_add_item.clicked.connect(self.add_item_to_bill)

        product_layout.addWidget(QLabel("Product:"))
        product_layout.addWidget(self.product_dropdown)
        product_layout.addWidget(QLabel("Qty:"))
        product_layout.addWidget(self.qty_input)
        product_layout.addWidget(btn_add_item)
        layout.addLayout(product_layout)

        # Bill table
        self.bill_table = QTableWidget()
        self.bill_table.setColumnCount(4)
        self.bill_table.setHorizontalHeaderLabels(["SKU", "Name", "Qty", "Price"])
        layout.addWidget(self.bill_table)

        # Total and actions
        total_layout = QHBoxLayout()
        self.total_label = QLabel("Total: 0.00")
        btn_save_bill = QPushButton("Save Bill (placeholder)")
        # btn_save_bill.clicked.connect(self.save_bill)  # implement later
        total_layout.addWidget(self.total_label)
        total_layout.addStretch()
        total_layout.addWidget(btn_save_bill)
        layout.addLayout(total_layout)

        self.billing_tab.setLayout(layout)
        self.load_products_for_billing()
        self.current_bill = []

    def load_products_for_billing(self):
        """Load products into the billing dropdown (name - price)"""
        session = SessionLocal()
        products = get_all_products(session)
        self.products_for_billing = products
        self.product_dropdown.clear()
        for p in products:
            # Display text, store id as userData
            self.product_dropdown.addItem(f"{p.name} — ₹{p.price:.2f}", p.id)
        session.close()

    def add_item_to_bill(self):
        """Add the selected product with quantity to the current bill (in-memory)"""
        product_id = self.product_dropdown.currentData()
        qty = int(self.qty_input.value())

        # Find product object
        product = next((p for p in self.products_for_billing if p.id == product_id), None)
        if not product:
            return

        item_total = float(product.price) * qty
        self.current_bill.append({
            "sku": product.sku,
            "name": product.name,
            "qty": qty,
            "price": item_total
        })

        self.update_bill_table()

    def update_bill_table(self):
        """Refresh the bill table and total label"""
        self.bill_table.setRowCount(len(self.current_bill))
        total_amount = 0.0
        for row, item in enumerate(self.current_bill):
            self.bill_table.setItem(row, 0, QTableWidgetItem(item["sku"]))
            self.bill_table.setItem(row, 1, QTableWidgetItem(item["name"]))
            self.bill_table.setItem(row, 2, QTableWidgetItem(str(item["qty"])))
            self.bill_table.setItem(row, 3, QTableWidgetItem(f"{item['price']:.2f}"))
            total_amount += float(item["price"])

        self.total_label.setText(f"Total: ₹{total_amount:.2f}")

    # =====================
    # INVOICES TAB
    # =====================
    def setup_invoices_tab(self):
        layout = QVBoxLayout()
        btn_invoice = QPushButton("Create Invoice (placeholder)")
        btn_invoice.clicked.connect(lambda: print("Invoice button clicked"))
        layout.addWidget(btn_invoice)
        self.invoices_tab.setLayout(layout)

    # =====================
    # REPORTS TAB
    # =====================
    def setup_reports_tab(self):
        layout = QVBoxLayout()
        btn_report = QPushButton("Generate Report (placeholder)")
        btn_report.clicked.connect(lambda: print("Report button clicked"))
        layout.addWidget(btn_report)
        self.reports_tab.setLayout(layout)

    # =====================
    # SETTINGS TAB
    # =====================
    def setup_settings_tab(self):
        layout = QVBoxLayout()
        btn_settings = QPushButton("Open Settings (placeholder)")
        btn_settings.clicked.connect(lambda: print("Settings button clicked"))
        layout.addWidget(btn_settings)
        self.settings_tab.setLayout(layout)

    # =====================
    # PRODUCT FUNCTIONS
    # =====================
    def load_products(self):
        """Load products to the Products table"""
        session = SessionLocal()
        products = get_all_products(session)
        self.product_table.setRowCount(len(products))
        for row, p in enumerate(products):
            self.product_table.setItem(row, 0, QTableWidgetItem(str(p.id)))
            self.product_table.setItem(row, 1, QTableWidgetItem(p.sku))
            self.product_table.setItem(row, 2, QTableWidgetItem(p.name))
            self.product_table.setItem(row, 3, QTableWidgetItem(f"{p.price:.2f}"))
        session.close()

    def add_product(self):
        """Open Add Product dialog and save to DB (then refresh lists)"""
        dialog = ProductDialog()
        if dialog.exec():
            data = dialog.get_data()
            session = SessionLocal()
            create_product(session, data)
            session.close()
            self.load_products()
            # reload billing dropdown as well so new products appear immediately
            self.load_products_for_billing()
