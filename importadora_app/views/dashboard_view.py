from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QGridLayout, QFrame, QPushButton)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

class DashboardView(QWidget):
    def __init__(self, inventory_controller, import_controller):
        super().__init__()
        self.inventory_controller = inventory_controller
        self.import_controller = import_controller
        self.setup_ui()
        self.actualizar_dashboard()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Título
        title_label = QLabel("Dashboard General")
        title_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        layout.addWidget(title_label)
        
        # Grid para las tarjetas de estadísticas
        stats_grid = QGridLayout()
        
        # Tarjetas de estadísticas de inventario
        self.inventario_stats_frame, self.inventario_stats_title = self.create_stats_frame("Estadísticas de Inventario")
        self.inventario_stats_layout = QVBoxLayout(self.inventario_stats_frame)
        self.inventario_stats_layout.addWidget(self.inventario_stats_title)
        stats_grid.addWidget(self.inventario_stats_frame, 0, 0)
        
        # Tarjetas de estadísticas de importaciones
        self.importaciones_stats_frame, self.importaciones_stats_title = self.create_stats_frame("Estadísticas de Importaciones")
        self.importaciones_stats_layout = QVBoxLayout(self.importaciones_stats_frame)
        self.importaciones_stats_layout.addWidget(self.importaciones_stats_title)
        stats_grid.addWidget(self.importaciones_stats_frame, 0, 1)
        
        # Tarjeta de alertas
        self.alertas_frame, self.alertas_title = self.create_stats_frame("Alertas de Stock")
        self.alertas_layout = QVBoxLayout(self.alertas_frame)
        self.alertas_layout.addWidget(self.alertas_title)
        stats_grid.addWidget(self.alertas_frame, 1, 0)
        
        # Tarjeta de acciones rápidas
        self.acciones_frame, self.acciones_title = self.create_stats_frame("Acciones Rápidas")
        self.acciones_layout = QVBoxLayout(self.acciones_frame)
        self.acciones_layout.addWidget(self.acciones_title)
        stats_grid.addWidget(self.acciones_frame, 1, 1)
        
        layout.addLayout(stats_grid)
        
        # Botón de actualización
        refresh_btn = QPushButton("Actualizar Dashboard")
        refresh_btn.clicked.connect(self.actualizar_dashboard)
        layout.addWidget(refresh_btn)

    def create_stats_frame(self, title):
        frame = QFrame()
        frame.setStyleSheet("""
            QFrame {
                background-color: #F5F5F5;
                border: 2px solid #E0E0E0;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        
        # Don't create layout here, let the caller create it
        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        title_label.setStyleSheet("color: #1976D2;")
        
        return frame, title_label

    def actualizar_dashboard(self):
        # Limpiar layouts anteriores
        self.clear_layout(self.inventario_stats_layout)
        self.clear_layout(self.importaciones_stats_layout)
        self.clear_layout(self.alertas_layout)
        self.clear_layout(self.acciones_layout)
        
        # Obtener estadísticas de inventario
        inventario_stats = self.inventory_controller.obtener_estadisticas_inventario()
        self.mostrar_estadisticas_inventario(inventario_stats)
        
        # Obtener estadísticas de importaciones
        importaciones_stats = self.import_controller.obtener_estadisticas_importaciones()
        self.mostrar_estadisticas_importaciones(importaciones_stats)
        
        # Mostrar alertas de stock
        self.mostrar_alertas_stock()
        
        # Mostrar acciones rápidas
        self.mostrar_acciones_rapidas()

    def mostrar_estadisticas_inventario(self, stats):
        stats_labels = [
            f"Total Productos: {stats['total_productos']}",
            f"Total Stock: {stats['total_stock']} unidades",
            f"Valor Inventario FOB: ${stats['valor_inventario_fob']:,.2f}",
            f"Valor Inventario Landed: ${stats['valor_inventario_landed']:,.2f}",
            f"Productos Bajo Mínimo: {stats['productos_bajo_minimo']}"
        ]
        
        for label_text in stats_labels:
            label = QLabel(label_text)
            label.setStyleSheet("color: #424242; padding: 4px; font-size: 11px;")
            self.inventario_stats_layout.addWidget(label)

    def mostrar_estadisticas_importaciones(self, stats):
        stats_labels = [
            f"Total Embarques: {stats['total_embarques']}",
            f"Embarques Procesados: {stats['embarques_procesados']}",
            f"Embarques Pendientes: {stats['embarques_pendientes']}",
            f"Total Gastos Importación: ${stats['total_gastos_importacion']:,.2f}"
        ]
        
        for label_text in stats_labels:
            label = QLabel(label_text)
            label.setStyleSheet("color: #424242; padding: 4px; font-size: 11px;")
            self.importaciones_stats_layout.addWidget(label)

    def mostrar_alertas_stock(self):
        productos_bajo_stock = self.inventory_controller.obtener_productos_bajo_stock_minimo()
        
        if productos_bajo_stock:
            alert_label = QLabel(f"⚠️ {len(productos_bajo_stock)} productos bajo stock mínimo")
            alert_label.setStyleSheet("color: #F44336; font-weight: bold; padding: 4px;")
            self.alertas_layout.addWidget(alert_label)
            
            for producto in productos_bajo_stock[:5]:  # Mostrar máximo 5
                producto_label = QLabel(f"• {producto['nombre']} (Stock: {producto['stock']})")
                producto_label.setStyleSheet("color: #D32F2F; padding: 4px; font-size: 11px;")
                self.alertas_layout.addWidget(producto_label)
        else:
            no_alert_label = QLabel("✅ No hay alertas de stock")
            no_alert_label.setStyleSheet("color: #4CAF50; padding: 4px; font-weight: bold;")
            self.alertas_layout.addWidget(no_alert_label)

    def mostrar_acciones_rapidas(self):
        acciones = [
            "📦 Registrar Nueva Importación",
            "📝 Agregar Producto",
            "📊 Generar Reporte",
            "🔄 Procesar Landed Cost"
        ]
        
        for accion in acciones:
            btn = QPushButton(accion)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #2196F3;
                    color: white;
                    border: none;
                    padding: 10px;
                    border-radius: 6px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #0b7dda;
                }
                QPushButton:pressed {
                    background-color: #0a6ec4;
                }
            """)
            self.acciones_layout.addWidget(btn)

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()