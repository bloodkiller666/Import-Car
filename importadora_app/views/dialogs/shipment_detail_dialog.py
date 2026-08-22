from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QMessageBox, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QTabWidget,
                             QWidget, QTextEdit)
from PyQt6.QtCore import Qt
from importadora_app.utils.exporters import ExcelExporter

class ShipmentDetailDialog(QDialog):
    def __init__(self, import_controller, embarque_id):
        super().__init__()
        self.import_controller = import_controller
        self.embarque_id = embarque_id
        self.setup_ui()
        self.cargar_datos()

    def setup_ui(self):
        self.setWindowTitle("Detalles del Embarque")
        self.setMinimumSize(900, 700)
        
        layout = QVBoxLayout(self)
        
        # Tab widget
        self.tabs = QTabWidget()
        
        # Tab de información general
        self.info_tab = QWidget()
        info_layout = QVBoxLayout(self.info_tab)
        
        # Información del embarque
        self.info_label = QLabel()
        self.info_label.setWordWrap(True)
        self.info_label.setStyleSheet("font-size: 12px; padding: 10px;")
        info_layout.addWidget(self.info_label)
        
        self.tabs.addTab(self.info_tab, "Información General")
        
        # Tab de detalle de productos
        self.products_tab = QWidget()
        products_layout = QVBoxLayout(self.products_tab)
        
        self.detalles_table = QTableWidget()
        self.detalles_table.setColumnCount(6)
        self.detalles_table.setHorizontalHeaderLabels([
            "SKU", "Producto", "Cantidad", "Precio FOB", "Valor FOB Total", "Acciones"
        ])
        
        self.detalles_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.detalles_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.detalles_table.setStyleSheet("""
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
        products_layout.addWidget(self.detalles_table)
        
        self.tabs.addTab(self.products_tab, "Detalle Productos")
        
        # Tab de cálculo de landed cost
        self.landed_cost_tab = QWidget()
        landed_cost_layout = QVBoxLayout(self.landed_cost_tab)
        
        # Botón para calcular landed cost
        calc_btn = QPushButton("🧮 Calcular Landed Cost")
        calc_btn.clicked.connect(self.calcular_landed_cost)
        calc_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                padding: 10px 16px;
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
        landed_cost_layout.addWidget(calc_btn)
        
        # Tabla de landed cost
        self.landed_cost_table = QTableWidget()
        self.landed_cost_table.setColumnCount(8)
        self.landed_cost_table.setHorizontalHeaderLabels([
            "SKU", "Cantidad", "Precio FOB", "Valor FOB", 
            "Proporción", "Gastos Asignados", "Costo Landed Unitario", "Costo Landed Total"
        ])
        
        self.landed_cost_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.landed_cost_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.landed_cost_table.setStyleSheet("""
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
        landed_cost_layout.addWidget(self.landed_cost_table)
        
        # Resumen del cálculo
        self.resumen_label = QLabel()
        self.resumen_label.setWordWrap(True)
        self.resumen_label.setStyleSheet("font-weight: bold; color: #2c3e50; padding: 10px;")
        landed_cost_layout.addWidget(self.resumen_label)
        
        # Botón para exportar landed cost
        export_btn = QPushButton("📊 Exportar Landed Cost")
        export_btn.clicked.connect(self.exportar_landed_cost)
        export_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px 16px;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        landed_cost_layout.addWidget(export_btn)
        
        self.tabs.addTab(self.landed_cost_tab, "Cálculo Landed Cost")
        
        layout.addWidget(self.tabs)
        
        # Botón de cerrar
        close_btn = QPushButton("Cerrar")
        close_btn.clicked.connect(self.accept)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #9E9E9E;
                color: white;
                border: none;
                padding: 10px 20px;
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
        layout.addWidget(close_btn)

    def cargar_datos(self):
        """Carga los datos del embarque"""
        try:
            resumen = self.import_controller.obtener_resumen_embarque(self.embarque_id)
            
            if resumen:
                # Mostrar información general
                embarque = resumen['embarque']
                resumen_data = resumen['resumen']
                
                info_text = f"""
                <h3>Información del Embarque</h3>
                <p><b>ID:</b> {embarque['id']}</p>
                <p><b>Contenedor:</b> {embarque['numero_contenedor']}</p>
                <p><b>BL/AWB:</b> {embarque['bl_awb']}</p>
                <p><b>Proveedor:</b> {embarque['proveedor']}</p>
                <p><b>Puerto Origen:</b> {embarque['puerto_origen']}</p>
                <p><b>Puerto Destino:</b> {embarque['puerto_destino']}</p>
                <p><b>Estado:</b> {embarque['estado']}</p>
                <p><b>Fecha Arribo:</b> {embarque.get('fecha_arribo', 'No especificada')}</p>
                <p><b>Fecha Registro:</b> {embarque['fecha_registro']}</p>
                
                <h3>Resumen de Gastos</h3>
                <p><b>Flete:</b> ${embarque['flete']:,.2f}</p>
                <p><b>Seguro:</b> ${embarque['seguro']:,.2f}</p>
                <p><b>Arancel:</b> ${embarque['arancel']:,.2f}</p>
                <p><b>Gastos Aduana:</b> ${embarque['gastos_aduana']:,.2f}</p>
                <p><b>Total Gastos:</b> ${resumen_data['total_gastos']:,.2f}</p>
                
                <h3>Resumen de Productos</h3>
                <p><b>Total Unidades:</b> {resumen_data['total_unidades']}</p>
                <p><b>Valor FOB Total:</b> ${resumen_data['valor_fob_total']:,.2f}</p>
                <p><b>Costo Total Embarque:</b> ${resumen_data['costo_total_embarque']:,.2f}</p>
                """
                
                self.info_label.setText(info_text)
                
                # Mostrar detalles de productos
                self.actualizar_tabla_detalles(resumen['detalles'])
                
                self.setWindowTitle(f"Detalles del Embarque - {embarque['numero_contenedor']}")
            else:
                QMessageBox.warning(self, "Error", "No se pudo cargar la información del embarque")
                self.reject()
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al cargar datos: {str(e)}")
            self.reject()

    def actualizar_tabla_detalles(self, detalles):
        """Actualiza la tabla de detalles del embarque"""
        self.detalles_table.setRowCount(0)
        
        for row, detalle in enumerate(detalles):
            self.detalles_table.insertRow(row)
            
            self.detalles_table.setItem(row, 0, QTableWidgetItem(detalle['sku_producto']))
            self.detalles_table.setItem(row, 1, QTableWidgetItem(detalle.get('producto_nombre', '')))
            self.detalles_table.setItem(row, 2, QTableWidgetItem(str(detalle['cantidad'])))
            self.detalles_table.setItem(row, 3, QTableWidgetItem(f"${detalle['precio_fob']:.2f}"))
            
            valor_fob_total = detalle['cantidad'] * detalle['precio_fob']
            self.detalles_table.setItem(row, 4, QTableWidgetItem(f"${valor_fob_total:,.2f}"))
            
            # Botón de acción (puedes agregar más funcionalidad aquí)
            info_btn = QPushButton("ℹ️")
            info_btn.setToolTip("Ver información")
            info_btn.setStyleSheet("width: 30px; height: 25px;")
            self.detalles_table.setCellWidget(row, 5, info_btn)

    def calcular_landed_cost(self):
        """Calcula y muestra el landed cost"""
        try:
            success, resultado = self.import_controller.calcular_landed_cost_por_valor_fob(self.embarque_id)
            
            if success:
                self.actualizar_tabla_landed_cost(resultado)
                
                # Calcular resumen
                total_gastos_asignados = sum(item['gastos_asignados'] for item in resultado)
                resumen_text = f"""
                <p><b>Total Gastos Asignados:</b> ${total_gastos_asignados:,.2f}</p>
                <p><b>Productos en el cálculo:</b> {len(resultado)}</p>
                """
                self.resumen_label.setText(resumen_text)
                
                QMessageBox.information(self, "Éxito", "Landed cost calculado exitosamente")
            else:
                QMessageBox.warning(self, "Advertencia", resultado)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al calcular landed cost: {str(e)}")

    def actualizar_tabla_landed_cost(self, datos_landed_cost):
        """Actualiza la tabla de landed cost"""
        self.landed_cost_table.setRowCount(0)
        
        for row, item in enumerate(datos_landed_cost):
            self.landed_cost_table.insertRow(row)
            
            self.landed_cost_table.setItem(row, 0, QTableWidgetItem(item['sku']))
            self.landed_cost_table.setItem(row, 1, QTableWidgetItem(str(item['cantidad'])))
            self.landed_cost_table.setItem(row, 2, QTableWidgetItem(f"${item['precio_fob']:.2f}"))
            self.landed_cost_table.setItem(row, 3, QTableWidgetItem(f"${item['valor_fob_total']:,.2f}"))
            self.landed_cost_table.setItem(row, 4, QTableWidgetItem(f"{item['proporcion_fob']:.4%}"))
            self.landed_cost_table.setItem(row, 5, QTableWidgetItem(f"${item['gastos_asignados']:,.2f}"))
            self.landed_cost_table.setItem(row, 6, QTableWidgetItem(f"${item['costo_landed_unitario']:.2f}"))
            self.landed_cost_table.setItem(row, 7, QTableWidgetItem(f"${item['costo_landed_total']:,.2f}"))

    def exportar_landed_cost(self):
        """Exporta el cálculo de landed cost a Excel"""
        try:
            success, resultado = self.import_controller.calcular_landed_cost_por_valor_fob(self.embarque_id)
            
            if success:
                success_export, message, filepath = ExcelExporter.exportar_landed_cost(
                    self.embarque_id, resultado
                )
                
                if success_export:
                    QMessageBox.information(self, "Éxito", message)
                else:
                    QMessageBox.warning(self, "Advertencia", message)
            else:
                QMessageBox.warning(self, "Advertencia", "Primero debe calcular el landed cost")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al exportar: {str(e)}")