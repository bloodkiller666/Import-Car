from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, 
                             QTableWidgetItem, QPushButton, QLineEdit, QLabel, 
                             QHeaderView, QMessageBox, QComboBox, QTabWidget,
                             QSplitter)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from importadora_app.utils.exporters import ExcelExporter
from importadora_app.views.dialogs.shipment_dialog import ShipmentDialog
from importadora_app.views.dialogs.shipment_detail_dialog import ShipmentDetailDialog

class ImportView(QWidget):
    def __init__(self, import_controller, inventory_controller):
        super().__init__()
        self.import_controller = import_controller
        self.inventory_controller = inventory_controller
        self.setup_ui()
        self.cargar_datos()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Header con título y botones de acción
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Gestión de Importaciones y Embarques")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #2c3e50;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Botones de acción
        add_btn = QPushButton("➕ Nuevo Embarque")
        add_btn.clicked.connect(self.nuevo_embarque)
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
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
        header_layout.addWidget(add_btn)
        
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
        
        # Barra de búsqueda y filtros
        search_layout = QHBoxLayout()
        
        search_label = QLabel("🔍 Buscar:")
        search_layout.addWidget(search_label)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Buscar por contenedor, BL/AWB o proveedor...")
        self.search_input.textChanged.connect(self.filtrar_embarques)
        search_layout.addWidget(self.search_input)
        
        filter_label = QLabel("Estado:")
        search_layout.addWidget(filter_label)
        
        self.status_filter = QComboBox()
        self.status_filter.addItem("Todos los estados")
        self.status_filter.addItem("Pendiente")
        self.status_filter.addItem("Procesado")
        self.status_filter.currentTextChanged.connect(self.filtrar_embarques)
        search_layout.addWidget(self.status_filter)
        
        layout.addLayout(search_layout)
        
        # Tabla de embarques
        self.table = QTableWidget()
        self.table.setColumnCount(10)
        self.table.setHorizontalHeaderLabels([
            "ID", "Contenedor", "BL/AWB", "Proveedor", "Origen", 
            "Destino", "Total Gastos", "Estado", "Fecha", "Acciones"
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
        """Carga todos los embarques en la tabla"""
        try:
            embarques = self.import_controller.listar_embarques()
            self.actualizar_tabla(embarques)
            self.status_label.setText(f"Mostrando {len(embarques)} embarques")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al cargar embarques: {str(e)}")

    def actualizar_tabla(self, embarques):
        """Actualiza la tabla con los embarques proporcionados"""
        self.table.setRowCount(0)
        
        for row, embarque in enumerate(embarques):
            self.table.insertRow(row)
            
            # ID
            self.table.setItem(row, 0, QTableWidgetItem(str(embarque['id'])))
            
            # Contenedor
            self.table.setItem(row, 1, QTableWidgetItem(embarque['numero_contenedor']))
            
            # BL/AWB
            self.table.setItem(row, 2, QTableWidgetItem(embarque['bl_awb']))
            
            # Proveedor
            self.table.setItem(row, 3, QTableWidgetItem(embarque['proveedor']))
            
            # Origen
            self.table.setItem(row, 4, QTableWidgetItem(embarque['puerto_origen']))
            
            # Destino
            self.table.setItem(row, 5, QTableWidgetItem(embarque['puerto_destino']))
            
            # Total gastos
            total_gastos = (embarque['flete'] + embarque['seguro'] + 
                          embarque['arancel'] + embarque['gastos_aduana'])
            self.table.setItem(row, 6, QTableWidgetItem(f"${total_gastos:,.2f}"))
            
            # Estado
            estado_item = QTableWidgetItem(embarque['estado'])
            if embarque['estado'] == 'Procesado':
                estado_item.setBackground(QColor(76, 175, 80))    # Verde
                estado_item.setForeground(QColor(255, 255, 255))   # Texto blanco
            elif embarque['estado'] == 'Pendiente':
                estado_item.setBackground(QColor(255, 235, 59))    # Amarillo
                estado_item.setForeground(QColor(51, 51, 51))      # Texto oscuro
            self.table.setItem(row, 7, estado_item)
            
            # Fecha
            self.table.setItem(row, 8, QTableWidgetItem(embarque['fecha_registro']))
            
            # Botones de acción
            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)
            actions_layout.setContentsMargins(2, 2, 2, 2)
            
            view_btn = QPushButton("👁️")
            view_btn.setToolTip("Ver detalles")
            view_btn.clicked.connect(lambda checked, id=embarque['id']: self.ver_detalles(id))
            view_btn.setStyleSheet("width: 30px; height: 25px;")
            actions_layout.addWidget(view_btn)
            
            edit_btn = QPushButton("✏️")
            edit_btn.setToolTip("Editar embarque")
            edit_btn.clicked.connect(lambda checked, id=embarque['id']: self.editar_embarque(id))
            edit_btn.setStyleSheet("width: 30px; height: 25px;")
            actions_layout.addWidget(edit_btn)
            
            process_btn = QPushButton("⚙️")
            process_btn.setToolTip("Procesar Landed Cost")
            process_btn.clicked.connect(lambda checked, id=embarque['id']: self.procesar_landed_cost(id))
            process_btn.setStyleSheet("width: 30px; height: 25px;")
            actions_layout.addWidget(process_btn)
            
            delete_btn = QPushButton("🗑️")
            delete_btn.setToolTip("Eliminar embarque")
            delete_btn.clicked.connect(lambda checked, id=embarque['id']: self.eliminar_embarque(id))
            delete_btn.setStyleSheet("width: 30px; height: 25px;")
            actions_layout.addWidget(delete_btn)
            
            self.table.setCellWidget(row, 9, actions_widget)

    def filtrar_embarques(self):
        """Filtra los embarques según el texto de búsqueda y estado"""
        texto_busqueda = self.search_input.text().lower()
        estado_filtro = self.status_filter.currentText()
        
        embarques = self.import_controller.listar_embarques()
        
        embarques_filtrados = []
        for embarque in embarques:
            coincide_busqueda = (
                texto_busqueda in embarque['numero_contenedor'].lower() or
                texto_busqueda in embarque['bl_awb'].lower() or
                texto_busqueda in embarque['proveedor'].lower()
            )
            
            coincide_estado = (
                estado_filtro == "Todos los estados" or
                embarque['estado'] == estado_filtro
            )
            
            if coincide_busqueda and coincide_estado:
                embarques_filtrados.append(embarque)
        
        self.actualizar_tabla(embarques_filtrados)
        self.status_label.setText(f"Mostrando {len(embarques_filtrados)} embarques (filtrados)")

    def nuevo_embarque(self):
        """Abre el diálogo para crear un nuevo embarque"""
        dialog = ShipmentDialog(self.import_controller, self.inventory_controller)
        if dialog.exec():
            self.cargar_datos()

    def editar_embarque(self, embarque_id):
        """Abre el diálogo para editar un embarque existente"""
        embarque = self.import_controller.obtener_embarque(embarque_id)
        if embarque:
            dialog = ShipmentDialog(self.import_controller, self.inventory_controller, embarque)
            if dialog.exec():
                self.cargar_datos()
        else:
            QMessageBox.warning(self, "Error", "Embarque no encontrado")

    def ver_detalles(self, embarque_id):
        """Abre el diálogo para ver los detalles del embarque"""
        dialog = ShipmentDetailDialog(self.import_controller, embarque_id)
        dialog.exec()

    def procesar_landed_cost(self, embarque_id):
        """Procesa el landed cost para un embarque"""
        reply = QMessageBox.question(
            self, 'Confirmar Procesamiento',
            '¿Está seguro de que desea procesar el landed cost para este embarque? '
            'Esto actualizará los costos de los productos y registrará las entradas en el kárdex.',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            success, resultado = self.import_controller.procesar_landed_cost(embarque_id)
            
            if success:
                QMessageBox.information(
                    self, "Éxito", 
                    f"Landed cost procesado exitosamente.\n"
                    f"Referencia: {resultado['referencia']}\n"
                    f"Productos actualizados: {len(resultado['detalle'])}"
                )
                self.cargar_datos()
            else:
                QMessageBox.critical(self, "Error", resultado)

    def eliminar_embarque(self, embarque_id):
        """Elimina un embarque después de confirmación"""
        reply = QMessageBox.question(
            self, 'Confirmar Eliminación',
            '¿Está seguro de que desea eliminar este embarque? '
            'Esto también eliminará todos los detalles asociados.',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            success, message = self.import_controller.eliminar_embarque(embarque_id)
            if success:
                QMessageBox.information(self, "Éxito", message)
                self.cargar_datos()
            else:
                QMessageBox.critical(self, "Error", message)

    def exportar_excel(self):
        """Exporta los embarques actuales a Excel"""
        try:
            embarques = self.import_controller.listar_embarques()
            success, message, filepath = ExcelExporter.exportar_embarques(embarques)
            
            if success:
                QMessageBox.information(self, "Éxito", message)
            else:
                QMessageBox.warning(self, "Advertencia", message)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al exportar: {str(e)}")