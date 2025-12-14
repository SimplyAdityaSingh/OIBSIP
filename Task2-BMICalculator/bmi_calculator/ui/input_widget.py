from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QComboBox, QMessageBox, QFormLayout, QInputDialog
)
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtGui import QPainter, QPixmap
import os

class DataEntryPanel(QWidget):
    """Widget for entering BMI calculation data."""
    
    # Custom signals
    calculation_requested = pyqtSignal(float, float)  # weight, height
    user_selection_changed = pyqtSignal(int)  # user_id
    new_user_requested = pyqtSignal(str)  # username
    
    def __init__(self, data_store):
        super().__init__()
        self.data_store = data_store
        self.bg_image = QPixmap(os.path.join(os.path.dirname(__file__), "background.png"))
        self._build_ui()
    
    def paintEvent(self, event):
        """Custom paint event to draw background image."""
        painter = QPainter(self)
        if not self.bg_image.isNull():
            painter.drawPixmap(self.rect(), self.bg_image)
        super().paintEvent(event)
    
    def _build_ui(self):
        """Construct the user interface."""
        main_layout = QVBoxLayout()
        
        # User selection section
        user_row = QHBoxLayout()
        self.user_dropdown = QComboBox()
        self.user_dropdown.currentIndexChanged.connect(self._on_user_selection_changed)
        self.add_user_button = QPushButton("Add New User")
        self.add_user_button.clicked.connect(self._handle_add_user)
        
        user_row.addWidget(QLabel("Select User:"))
        user_row.addWidget(self.user_dropdown)
        user_row.addWidget(self.add_user_button)
        main_layout.addLayout(user_row)
        
        # Input form section
        form = QFormLayout()
        self.weight_field = QLineEdit()
        self.weight_field.setPlaceholderText("Enter weight in kg")
        self.height_field = QLineEdit()
        self.height_field.setPlaceholderText("Enter height in meters")
        
        form.addRow("Body Weight (kg):", self.weight_field)
        form.addRow("Body Height (m):", self.height_field)
        main_layout.addLayout(form)
        
        # Calculate button
        self.calculate_button = QPushButton("Calculate My BMI")
        self.calculate_button.clicked.connect(self._handle_calculation)
        main_layout.addWidget(self.calculate_button)
        
        self.setLayout(main_layout)
        self._reload_user_list()
    
    def _reload_user_list(self):
        """Refresh the user dropdown with current data."""
        self.user_dropdown.blockSignals(True)
        self.user_dropdown.clear()
        
        users = self.data_store.fetch_all_users()
        for user_id, username in users:
            self.user_dropdown.addItem(username, user_id)
        
        self.user_dropdown.blockSignals(False)
        
        if self.user_dropdown.count() > 0:
            self._on_user_selection_changed()
    
    def _handle_add_user(self):
        """Handle the add user button click."""
        username, confirmed = QInputDialog.getText(
            self, "Register New User", "Enter username:"
        )
        if confirmed and username:
            self.new_user_requested.emit(username)
    
    def _on_user_selection_changed(self):
        """Handle user dropdown selection change."""
        user_id = self.user_dropdown.currentData()
        if user_id is not None:
            self.user_selection_changed.emit(user_id)
    
    def _handle_calculation(self):
        """Handle calculate button click."""
        try:
            weight = float(self.weight_field.text())
            height = float(self.height_field.text())
            self.calculation_requested.emit(weight, height)
        except ValueError:
            QMessageBox.warning(
                self, "Invalid Input",
                "Please enter valid numeric values for weight and height."
            )
    
    def refresh_users(self):
        """Public method to refresh user list."""
        self._reload_user_list()
