from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTabWidget, QLabel, QPushButton, QStatusBar, 
                             QMessageBox, QFrame)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon

class MainWindow(QMainWindow):
    def __init__(self, inventory_controller, import_controller):
        super().__init__()
        self.inventory_controller = inventory_controller
        self.import_controller = import_controller
        
        self.setWindowTitle("Sistema de Gestión de Inventario - Importadora Logística")
        self.setGeometry(100, 100, 1200, 800)
        
        self.setup_ui()
        self.setup_status_bar()

    def setup_ui(self):
        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal
        main_layout = QVBoxLayout(central_widget)
        
        # Header
        header = self.create_header()
        main_layout.addWidget(header)
        
        # Tab widget para diferentes módulos
        self.tabs = QTabWidget()
        self.tabs.setTabPosition(QTabWidget.TabPosition.North)
        
        # Importar las vistas aquí (se crearán después)
        from importadora_app.views.inventory_view import InventoryView
        from importadora_app.views.import_view import ImportView
        from importadora_app.views.kardex_view import KardexView
        from importadora_app.views.dashboard_view import DashboardView
        
        # Crear instancias de las vistas
        self.inventory_view = InventoryView(self.inventory_controller)
        self.import_view = ImportView(self.import_controller, self.inventory_controller)
        self.kardex_view = KardexView(self.inventory_controller)
        self.dashboard_view = DashboardView(self.inventory_controller, self.import_controller)
        
        # Agregar vistas como tabs
        self.tabs.addTab(self.dashboard_view, "Dashboard")
        self.tabs.addTab(self.inventory_view, "Inventario")
        self.tabs.addTab(self.import_view, "Importaciones")
        self.tabs.addTab(self.kardex_view, "Kárdex")
        
        main_layout.addWidget(self.tabs)

    def create_header(self):
        header_frame = QFrame()
        header_frame.setStyleSheet("""
            QFrame {
                background-color: #1976D2;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        
        header_layout = QHBoxLayout(header_frame)
        
        title_label = QLabel("Sistema de Gestión de Inventario")
        title_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 18px;
                font-weight: bold;
            }
        """)
        
        subtitle_label = QLabel("Importadora Logística")
        subtitle_label.setStyleSheet("""
            QLabel {
                color: #E3F2FD;
                font-size: 12px;
            }
        """)
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        header_layout.addWidget(subtitle_label)
        
        return header_frame

    def setup_status_bar(self):
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Sistema listo - Importadora Logística")

    def update_status(self, message):
        self.status_bar.showMessage(message)

    def show_message(self, title, message, icon=QMessageBox.Icon.Information):
        msg_box = QMessageBox()
        msg_box.setIcon(icon)
        msg_box.setWindowTitle(title)
        msg_box.setText(message)
        msg_box.exec()

    def refresh_all_views(self):
        """Actualiza todas las vistas cuando hay cambios en los datos"""
        self.inventory_view.cargar_datos()
        self.import_view.cargar_datos()
        self.kardex_view.cargar_datos()
        self.dashboard_view.actualizar_dashboard()

    def closeEvent(self, event):
        """Maneja el evento de cierre de la aplicación"""
        reply = QMessageBox.question(
            self, 'Confirmar Salida',
            '¿Está seguro de que desea salir de la aplicación?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            event.accept()
        else:
            event.ignore()