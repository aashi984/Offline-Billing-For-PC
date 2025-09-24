# src/ui/dialogs.py
from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QLabel, QPushButton, QFormLayout

class ProductDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Add Product")
        self.resize(300, 200)

        self.sku_input = QLineEdit()
        self.name_input = QLineEdit()
        self.price_input = QLineEdit()
        self.stock_input = QLineEdit()

        form = QFormLayout()
        form.addRow("SKU:", self.sku_input)
        form.addRow("Name:", self.name_input)
        form.addRow("Price:", self.price_input)
        form.addRow("Stock:", self.stock_input)

        btn_save = QPushButton("Save")
        btn_save.clicked.connect(self.accept)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addWidget(btn_save)
        self.setLayout(layout)

    def get_data(self):
        return {
            "sku": self.sku_input.text(),
            "name": self.name_input.text(),
            "price": float(self.price_input.text()),
            "stock": int(self.stock_input.text())
        }
