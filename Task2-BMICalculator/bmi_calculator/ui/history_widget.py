from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QHeaderView, QPushButton
)
from PyQt6.QtGui import QPainter, QPixmap
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.dates as mdates
import datetime
import os

class TrendsDisplayPanel(QWidget):
    """Widget for displaying BMI history and trends."""
    
    def __init__(self):
        super().__init__()
        self.bg_image = QPixmap(os.path.join(os.path.dirname(__file__), "history_background.png"))
        self._build_ui()
    
    def paintEvent(self, event):
        """Custom paint event to draw background image."""
        painter = QPainter(self)
        if not self.bg_image.isNull():
            painter.drawPixmap(self.rect(), self.bg_image)
        super().paintEvent(event)
    
    def _build_ui(self):
        """Construct the user interface."""
        layout = QVBoxLayout()
        
        # Chart section
        self.chart_figure = Figure()
        self.chart_figure.patch.set_alpha(0.0)
        self.chart_canvas = FigureCanvas(self.chart_figure)
        self.chart_canvas.setStyleSheet("background: transparent;")
        layout.addWidget(self.chart_canvas)
        
        # Data table section
        self.history_table = QTableWidget()
        self.history_table.setColumnCount(4)
        self.history_table.setHorizontalHeaderLabels(
            ["Recorded Date", "Weight (kg)", "Height (m)", "BMI Value"]
        )
        self.history_table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )
        self.history_table.setStyleSheet(
            "background-color: rgba(21, 21, 21, 160); color: #f5f5f5; gridline-color: #444;"
        )
        layout.addWidget(self.history_table)
        
        # Clear history button
        self.clear_history_button = QPushButton("Delete All History")
        self.clear_history_button.setStyleSheet(
            "background-color: #d32f2f; color: white;"
        )
        layout.addWidget(self.clear_history_button)
        
        self.setLayout(layout)
    
    def update_data(self, records):
        """Update the display with new BMI records."""
        # Update table
        self.history_table.setRowCount(len(records))
        date_list = []
        bmi_list = []
        
        for row_index, (weight, height, bmi, timestamp) in enumerate(records):
            # Parse timestamp
            try:
                date_obj = datetime.datetime.strptime(timestamp, '%Y-%m-%d %H:%M:%S')
            except ValueError:
                date_obj = datetime.datetime.now()
            
            self.history_table.setItem(row_index, 0, QTableWidgetItem(timestamp))
            self.history_table.setItem(row_index, 1, QTableWidgetItem(str(weight)))
            self.history_table.setItem(row_index, 2, QTableWidgetItem(str(height)))
            self.history_table.setItem(row_index, 3, QTableWidgetItem(f"{bmi:.2f}"))
            
            date_list.append(date_obj)
            bmi_list.append(bmi)
        
        # Update chart
        self._render_chart(date_list, bmi_list)
    
    def _render_chart(self, dates, bmi_values):
        """Render the BMI trend chart."""
        self.chart_figure.clear()
        chart_axis = self.chart_figure.add_subplot(111)
        
        # Transparent backgrounds
        self.chart_figure.patch.set_facecolor('none')
        chart_axis.set_facecolor((0.05, 0.05, 0.05, 0.75))
        
        if dates:
            # Plot with orange line and cyan markers
            line_plot, = chart_axis.plot(
                dates, bmi_values,
                marker='D', linestyle='-',
                linewidth=2.5, markersize=9
            )
            line_plot.set_color('#ff9500')  # Orange line
            line_plot.set_markerfacecolor('#00d9ff')  # Cyan markers
            line_plot.set_markeredgecolor('#0099cc')
            
            chart_axis.set_title(
                "BMI Progress Over Time",
                color='#f5f5f5', fontsize=13, fontweight='bold'
            )
            chart_axis.set_xlabel("Date", color='#aaaaaa')
            chart_axis.set_ylabel("BMI Value", color='#aaaaaa')
            
            # Style ticks and spines
            chart_axis.tick_params(axis='x', colors='#aaaaaa')
            chart_axis.tick_params(axis='y', colors='#aaaaaa')
            
            for spine in chart_axis.spines.values():
                spine.set_color('#2a2a2a')
            
            chart_axis.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
            chart_axis.xaxis.set_major_locator(mdates.AutoDateLocator())
            self.chart_figure.autofmt_xdate()
            chart_axis.grid(True, color='#2a2a2a', linestyle='--', alpha=0.7)
        
        self.chart_canvas.draw()
