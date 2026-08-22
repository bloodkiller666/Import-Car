from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, 
                             QTableWidgetItem, QPushButton, QLineEdit, QLabel, 
                             QHeaderView, QMessageBox, QComboBox, QDateEdit)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QColor
from importadora_app.utils.exporters import ExcelExporter

class KardexView(QWidget):
    def __init__(self, inventory_controller):
        super().__init__()
        self.inventory_controller = inventory_controller
        self.setup_ui()
        self.cargar_datos()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Header con título y botones de acción
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Kárdex de Movimientos")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #2c3e50;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Botones de acción
        export_btn = QPushButton("📊 Exportar Excel")
        export_btn.clicked.connect(self.exportar_excel)
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                padding: 8px 16px;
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
        header_layout.addWidget(export_btn)
        
        refresh_btn = QPushButton("🔄 Actualizar")
        refresh_btn.clicked.connect(self.cargar_datos)
        refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #9E9E9E;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #757575;
            }
            QPushButton:pressed {
                background-color: #616161;
            }
        """)
        header_layout.addWidget(refresh_btn)
        
        layout.addLayout(header_layout)
        
        # Barra de filtros
        filter_layout = QHBoxLayout()
        
        search_label = QLabel("🔍 Producto:")
        filter_layout.addWidget(search_label)
        
        self.product_search = QLineEdit()
        self.product_search.setPlaceholderText("Buscar por SKU o nombre...")
        self.product_search.textChanged.connect(self.filtrar_movimientos)
        filter_layout.addWidget(self.product_search)
        
        type_label = QLabel("Tipo:")
        filter_layout.addWidget(type_label)
        
        self.type_filter = QComboBox()
        self.type_filter.addItem("Todos los tipos")
        self.type_filter.addItem("ENTRADA")
        self.type_filter.addItem("SALIDA")
        self.type_filter.addItem("AJUSTE_POSITIVO")
        self.type_filter.addItem("AJUSTE_NEGATIVO")
        self.type_filter.addItem("ENTRADA_IMPORTACION")
        self.type_filter.currentTextChanged.connect(self.filtrar_movimientos)
        filter_layout.addWidget(self.type_filter)
        
        date_label = QLabel("Fecha desde:")
        filter_layout.addWidget(date_label)
        
        self.date_from = QDateEdit()
        self.date_from.setCalendarPopup(True)
        self.date_from.setDate(QDate.currentDate().addDays(-30))
        self.date_from.dateChanged.connect(self.filtrar_movimientos)
        filter_layout.addWidget(self.date_from)
        
        layout.addLayout(filter_layout)
        
        # Tabla de movimientos
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "ID", "SKU", "Producto", "Tipo Movimiento", "Cantidad", 
            "Fecha", "Referencia", "Usuario"
        ])
        
        # Configurar la tabla
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setStyleSheet("""
            QTableWidget {
                gridline-color: #E0E0E0;
                background-color: white;
                border: 1px solid #BDBDBD;
                border-radius: 4px;
            }
            QTableWidget::item {
                padding: 8px;
                border-bottom: 1px solid #EEEEEE;
            }
            QTableWidget::item:selected {
                background-color: #E3F2FD;
                color: #1976D2;
            }
            QHeaderView::section {
                background-color: #1976D2;
                color: white;
                padding: 8px;
                border: none;
                border-right: 1px solid #1565C0;
                border-bottom: 2px solid #0D47A1;
                font-weight: bold;
            }
            QTableWidget::item:hover {
                background-color: #F5F5F5;
            }
        """)
        
        layout.addWidget(self.table)
        
        # Barra de estado
        self.status_label = QLabel("Listo")
        self.status_label.setStyleSheet("color: #7f8c8d; font-style: italic;")
        layout.addWidget(self.status_label)

    def cargar_datos(self):
        """Carga todos los movimientos en la tabla"""
        try:
            movimientos = self.inventory_controller.obtener_kardex_general()
            self.actualizar_tabla(movimientos)
            self.status_label.setText(f"Mostrando {len(movimientos)} movimientos")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al cargar movimientos: {str(e)}")

    def actualizar_tabla(self, movimientos):
        """Actualiza la tabla con los movimientos proporcionados"""
        self.table.setRowCount(0)
        
        for row, movimiento in enumerate(movimientos):
            self.table.insertRow(row)
            
            # ID
            self.table.setItem(row, 0, QTableWidgetItem(str(movimiento['id'])))
            
            # SKU
            self.table.setItem(row, 1, QTableWidgetItem(movimiento['sku_producto']))
            
            # Producto
            self.table.setItem(row, 2, QTableWidgetItem(movimiento.get('producto_nombre', '')))
            
            # Tipo de movimiento
            tipo_item = QTableWidgetItem(movimiento['tipo_movimiento'])
            if movimiento['tipo_movimiento'] in ['ENTRADA', 'ENTRADA_IMPORTACION', 'AJUSTE_POSITIVO']:
                tipo_item.setBackground(QColor(76, 175, 80))    # Verde
                tipo_item.setForeground(QColor(255, 255, 255))   # Texto blanco
            elif movimiento['tipo_movimiento'] in ['SALIDA', 'AJUSTE_NEGATIVO']:
                tipo_item.setBackground(QColor(244, 67, 54))    # Rojo
                tipo_item.setForeground(QColor(255, 255, 255))   # Texto blanco
            self.table.setItem(row, 3, tipo_item)
            
            # Cantidad
            cantidad_item = QTableWidgetItem(str(movimiento['cantidad']))
            if movimiento['tipo_movimiento'] in ['ENTRADA', 'ENTRADA_IMPORTACION', 'AJUSTE_POSITIVO']:
                cantidad_item.setText(f"+{movimiento['cantidad']}")
            else:
                cantidad_item.setText(f"-{movimiento['cantidad']}")
            self.table.setItem(row, 4, cantidad_item)
            
            # Fecha
            self.table.setItem(row, 5, QTableWidgetItem(movimiento['fecha']))
            
            # Referencia
            self.table.setItem(row, 6, QTableWidgetItem(movimiento.get('referencia_embarque', '')))
            
            # Usuario
            self.table.setItem(row, 7, QTableWidgetItem(movimiento['usuario']))

    def filtrar_movimientos(self):
        """Filtra los movimientos según los criterios seleccionados"""
        texto_busqueda = self.product_search.text().lower()
        tipo_filtro = self.type_filter.currentText()
        fecha_desde = self.date_from.date().toString("yyyy-MM-dd")
        
        movimientos = self.inventory_controller.obtener_kardex_general()
        
        movimientos_filtrados = []
        for movimiento in movimientos:
            coincide_busqueda = (
                texto_busqueda in movimiento['sku_producto'].lower() or
                texto_busqueda in movimiento.get('producto_nombre', '').lower()
            )
            
            coincide_tipo = (
                tipo_filtro == "Todos los tipos" or
                movimiento['tipo_movimiento'] == tipo_filtro
            )
            
            coincide_fecha = movimiento['fecha'] >= fecha_desde
            
            if coincide_busqueda and coincide_tipo and coincide_fecha:
                movimientos_filtrados.append(movimiento)
        
        self.actualizar_tabla(movimientos_filtrados)
        self.status_label.setText(f"Mostrando {len(movimientos_filtrados)} movimientos (filtrados)")

    def exportar_excel(self):
        """Exporta el kárdex actual a Excel"""
        try:
            movimientos = self.inventory_controller.obtener_kardex_general()
            success, message, filepath = ExcelExporter.exportar_kardex(movimientos)
            
            if success:
                QMessageBox.information(self, "Éxito", message)
            else:
                QMessageBox.warning(self, "Advertencia", message)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al exportar: {str(e)}")