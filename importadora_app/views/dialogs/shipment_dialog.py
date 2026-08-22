from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QDoubleSpinBox, QPushButton, 
                             QMessageBox, QFormLayout, QComboBox, QDateEdit,
                             QTableWidget, QTableWidgetItem, QHeaderView,
                             QTabWidget, QWidget)
from PyQt6.QtCore import Qt, QDate
from importadora_app.database.models import Embarque, DetalleEmbarque, Producto

class ShipmentDialog(QDialog):
    def __init__(self, import_controller, inventory_controller, embarque=None):
        super().__init__()
        self.import_controller = import_controller
        self.inventory_controller = inventory_controller
        self.embarque = embarque
        self.detalles = []
        self.setup_ui()
        
        if embarque:
            self.cargar_datos_embarque()

    def setup_ui(self):
        self.setWindowTitle("Agregar/Editar Embarque")
        self.setMinimumSize(800, 600)
        
        layout = QVBoxLayout(self)
        
        # Tab widget para separar datos generales y detalles
        self.tabs = QTabWidget()
        
        # Tab de datos generales
        self.general_tab = QWidget()
        general_layout = QVBoxLayout(self.general_tab)
        
        # Formulario de datos generales
        form_layout = QFormLayout()
        
        # Número de contenedor
        self.contenedor_input = QLineEdit()
        self.contenedor_input.setPlaceholderText("Ej: MSCU1234567")
        form_layout.addRow("N° Contenedor:", self.contenedor_input)
        
        # BL/AWB
        self.bl_awb_input = QLineEdit()
        self.bl_awb_input.setPlaceholderText("Ej: 1234567890")
        form_layout.addRow("BL/AWB:", self.bl_awb_input)
        
        # Proveedor
        self.proveedor_input = QLineEdit()
        self.proveedor_input.setPlaceholderText("Nombre del proveedor")
        form_layout.addRow("Proveedor:", self.proveedor_input)
        
        # Puerto de origen
        self.puerto_origen_input = QComboBox()
        self.puerto_origen_input.setEditable(True)
        self.puerto_origen_input.addItems(["Shanghai", "Ningbo", "Shenzhen", "Hong Kong", 
                                           "Busan", "Tokyo", "Singapur", "Hamburgo", "Rotterdam"])
        form_layout.addRow("Puerto Origen:", self.puerto_origen_input)
        
        # Puerto de destino
        self.puerto_destino_input = QComboBox()
        self.puerto_destino_input.setEditable(True)
        self.puerto_destino_input.addItems(["Valparaíso", "San Antonio", "Iquique", 
                                           "Antofagasta", "Callao", "Buenos Aires"])
        form_layout.addRow("Puerto Destino:", self.puerto_destino_input)
        
        # Flete
        self.flete_input = QDoubleSpinBox()
        self.flete_input.setRange(0, 10000000)
        self.flete_input.setDecimals(2)
        self.flete_input.setValue(0.00)
        form_layout.addRow("Flete ($):", self.flete_input)
        
        # Seguro
        self.seguro_input = QDoubleSpinBox()
        self.seguro_input.setRange(0, 1000000)
        self.seguro_input.setDecimals(2)
        self.seguro_input.setValue(0.00)
        form_layout.addRow("Seguro ($):", self.seguro_input)
        
        # Arancel
        self.arancel_input = QDoubleSpinBox()
        self.arancel_input.setRange(0, 10000000)
        self.arancel_input.setDecimals(2)
        self.arancel_input.setValue(0.00)
        form_layout.addRow("Arancel ($):", self.arancel_input)
        
        # Gastos de aduana
        self.gastos_aduana_input = QDoubleSpinBox()
        self.gastos_aduana_input.setRange(0, 1000000)
        self.gastos_aduana_input.setDecimals(2)
        self.gastos_aduana_input.setValue(0.00)
        form_layout.addRow("Gastos Aduana ($):", self.gastos_aduana_input)
        
        # Estado
        self.estado_input = QComboBox()
        self.estado_input.addItems(["Pendiente", "Procesado"])
        form_layout.addRow("Estado:", self.estado_input)
        
        # Fecha de arribo
        self.fecha_arribo_input = QDateEdit()
        self.fecha_arribo_input.setCalendarPopup(True)
        self.fecha_arribo_input.setDate(QDate.currentDate())
        form_layout.addRow("Fecha Arribo:", self.fecha_arribo_input)
        
        general_layout.addLayout(form_layout)
        
        # Resumen de gastos
        self.resumen_label = QLabel("Total Gastos: $0.00")
        self.resumen_label.setStyleSheet("font-weight: bold; color: #2c3e50;")
        general_layout.addWidget(self.resumen_label)
        
        # Conectar cambios para actualizar resumen
        self.flete_input.valueChanged.connect(self.actualizar_resumen)
        self.seguro_input.valueChanged.connect(self.actualizar_resumen)
        self.arancel_input.valueChanged.connect(self.actualizar_resumen)
        self.gastos_aduana_input.valueChanged.connect(self.actualizar_resumen)
        
        self.tabs.addTab(self.general_tab, "Datos Generales")
        
        # Tab de detalles del embarque
        self.details_tab = QWidget()
        details_layout = QVBoxLayout(self.details_tab)
        
        # Botón para agregar producto
        add_product_btn = QPushButton("➕ Agregar Producto al Embarque")
        add_product_btn.clicked.connect(self.agregar_producto_detalle)
        add_product_btn.setStyleSheet("""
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
        details_layout.addWidget(add_product_btn)
        
        # Tabla de detalles
        self.detalles_table = QTableWidget()
        self.detalles_table.setColumnCount(5)
        self.detalles_table.setHorizontalHeaderLabels([
            "SKU", "Producto", "Cantidad", "Precio FOB", "Acciones"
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
        details_layout.addWidget(self.detalles_table)
        
        self.tabs.addTab(self.details_tab, "Detalle Productos")
        
        layout.addWidget(self.tabs)
        
        # Botones
        button_layout = QHBoxLayout()
        
        save_btn = QPushButton("Guardar")
        save_btn.clicked.connect(self.guardar_embarque)
        save_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px 20px;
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
        button_layout.addWidget(save_btn)
        
        cancel_btn = QPushButton("Cancelar")
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #F44336;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #d32f2f;
            }
            QPushButton:pressed {
                background-color: #c62828;
            }
        """)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)

    def cargar_datos_embarque(self):
        """Carga los datos del embarque en el formulario"""
        self.contenedor_input.setText(self.embarque['numero_contenedor'])
        self.bl_awb_input.setText(self.embarque['bl_awb'])
        self.proveedor_input.setText(self.embarque['proveedor'])
        
        # Cargar puertos
        puerto_origen = self.embarque.get('puerto_origen', '')
        if puerto_origen:
            index = self.puerto_origen_input.findText(puerto_origen)
            if index >= 0:
                self.puerto_origen_input.setCurrentIndex(index)
            else:
                self.puerto_origen_input.setEditText(puerto_origen)
        
        puerto_destino = self.embarque.get('puerto_destino', '')
        if puerto_destino:
            index = self.puerto_destino_input.findText(puerto_destino)
            if index >= 0:
                self.puerto_destino_input.setCurrentIndex(index)
            else:
                self.puerto_destino_input.setEditText(puerto_destino)
        
        self.flete_input.setValue(self.embarque['flete'])
        self.seguro_input.setValue(self.embarque['seguro'])
        self.arancel_input.setValue(self.embarque['arancel'])
        self.gastos_aduana_input.setValue(self.embarque['gastos_aduana'])
        
        estado = self.embarque.get('estado', 'Pendiente')
        index = self.estado_input.findText(estado)
        if index >= 0:
            self.estado_input.setCurrentIndex(index)
        
        # Cargar fecha de arribo si existe
        if self.embarque.get('fecha_arribo'):
            fecha = QDate.fromString(self.embarque['fecha_arribo'], "yyyy-MM-dd")
            if fecha.isValid():
                self.fecha_arribo_input.setDate(fecha)
        
        # Cargar detalles del embarque
        if self.embarque['id']:
            detalles = self.import_controller.obtener_detalle_embarque(self.embarque['id'])
            for detalle in detalles:
                self.detalles.append({
                    'sku': detalle['sku_producto'],
                    'cantidad': detalle['cantidad'],
                    'precio_fob': detalle['precio_fob'],
                    'nombre_producto': detalle.get('producto_nombre', '')
                })
            self.actualizar_tabla_detalles()

    def actualizar_resumen(self):
        """Actualiza el resumen de gastos"""
        total = (self.flete_input.value() + self.seguro_input.value() + 
                self.arancel_input.value() + self.gastos_aduana_input.value())
        self.resumen_label.setText(f"Total Gastos: ${total:,.2f}")

    def agregar_producto_detalle(self):
        """Abre un diálogo para agregar un producto al embarque"""
        # Crear un diálogo simple para seleccionar producto
        dialog = ProductSelectDialog(self.inventory_controller)
        if dialog.exec():
            producto_sku = dialog.get_selected_sku()
            if producto_sku:
                # Verificar si el producto ya está en la lista
                for detalle in self.detalles:
                    if detalle['sku'] == producto_sku:
                        QMessageBox.warning(self, "Advertencia", 
                                          "Este producto ya está en el embarque")
                        return
                
                # Agregar detalle
                producto = self.inventory_controller.obtener_producto(producto_sku)
                self.detalles.append({
                    'sku': producto_sku,
                    'cantidad': 1,
                    'precio_fob': producto['costo_fob'],
                    'nombre_producto': producto['nombre']
                })
                self.actualizar_tabla_detalles()

    def actualizar_tabla_detalles(self):
        """Actualiza la tabla de detalles"""
        self.detalles_table.setRowCount(0)
        
        for row, detalle in enumerate(self.detalles):
            self.detalles_table.insertRow(row)
            
            self.detalles_table.setItem(row, 0, QTableWidgetItem(detalle['sku']))
            self.detalles_table.setItem(row, 1, QTableWidgetItem(detalle['nombre_producto']))
            
            # Cantidad editable
            cantidad_item = QTableWidgetItem(str(detalle['cantidad']))
            self.detalles_table.setItem(row, 2, cantidad_item)
            
            # Precio FOB editable
            precio_item = QTableWidgetItem(f"{detalle['precio_fob']:.2f}")
            self.detalles_table.setItem(row, 3, precio_item)
            
            # Botón de eliminar
            delete_btn = QPushButton("🗑️")
            delete_btn.clicked.connect(lambda checked, idx=row: self.eliminar_detalle(idx))
            self.detalles_table.setCellWidget(row, 4, delete_btn)

    def eliminar_detalle(self, index):
        """Elimina un detalle de la lista"""
        if 0 <= index < len(self.detalles):
            del self.detalles[index]
            self.actualizar_tabla_detalles()

    def guardar_embarque(self):
        """Guarda el embarque (nuevo o editado)"""
        # Validar campos requeridos
        if not self.contenedor_input.text().strip():
            QMessageBox.warning(self, "Error", "El número de contenedor es obligatorio")
            return
        
        if not self.bl_awb_input.text().strip():
            QMessageBox.warning(self, "Error", "El BL/AWB es obligatorio")
            return
        
        try:
            # Crear objeto embarque
            embarque = Embarque(
                id=self.embarque['id'] if self.embarque else None,
                numero_contenedor=self.contenedor_input.text().strip(),
                bl_awb=self.bl_awb_input.text().strip(),
                proveedor=self.proveedor_input.text().strip(),
                puerto_origen=self.puerto_origen_input.currentText(),
                puerto_destino=self.puerto_destino_input.currentText(),
                flete=self.flete_input.value(),
                seguro=self.seguro_input.value(),
                arancel=self.arancel_input.value(),
                gastos_aduana=self.gastos_aduana_input.value(),
                estado=self.estado_input.currentText(),
                fecha_arribo=self.fecha_arribo_input.date().toString("yyyy-MM-dd")
            )
            
            if self.embarque:
                # Editar embarque existente
                success, message = self.import_controller.actualizar_embarque(embarque)
                embarque_id = self.embarque['id']
            else:
                # Crear nuevo embarque
                success, message = self.import_controller.crear_embarque(embarque)
                if success:
                    # Obtener el ID del embarque creado
                    embarque_creado = self.import_controller.listar_embarques()[-1]
                    embarque_id = embarque_creado['id']
            
            if success:
                # Guardar detalles
                if self.embarque:
                    # Eliminar detalles anteriores
                    self.import_controller.obtener_detalle_embarque(embarque_id)
                    # Nota: Aquí deberíamos implementar la eliminación de detalles antiguos
                
                for detalle in self.detalles:
                    detalle_obj = DetalleEmbarque(
                        embarque_id=embarque_id,
                        sku_producto=detalle['sku'],
                        cantidad=detalle['cantidad'],
                        precio_fob=detalle['precio_fob']
                    )
                    self.import_controller.agregar_producto_embarque(detalle_obj)
                
                QMessageBox.information(self, "Éxito", message)
                self.accept()
            else:
                QMessageBox.critical(self, "Error", message)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al guardar embarque: {str(e)}")


class ProductSelectDialog(QDialog):
    def __init__(self, inventory_controller):
        super().__init__()
        self.inventory_controller = inventory_controller
        self.selected_sku = None
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Seleccionar Producto")
        self.setMinimumSize(500, 400)
        
        layout = QVBoxLayout(self)
        
        # Tabla de productos
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["SKU", "Nombre", "Categoría", "Costo FOB"])
        
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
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
        
        # Cargar productos
        productos = self.inventory_controller.listar_productos()
        for row, producto in enumerate(productos):
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(producto['sku']))
            self.table.setItem(row, 1, QTableWidgetItem(producto['nombre']))
            self.table.setItem(row, 2, QTableWidgetItem(producto.get('categoria', '')))
            self.table.setItem(row, 3, QTableWidgetItem(f"${producto['costo_fob']:.2f}"))
        
        self.table.doubleClicked.connect(self.seleccionar_producto)
        layout.addWidget(self.table)
        
        # Botones
        button_layout = QHBoxLayout()
        
        select_btn = QPushButton("Seleccionar")
        select_btn.clicked.connect(self.seleccionar_producto)
        button_layout.addWidget(select_btn)
        
        cancel_btn = QPushButton("Cancelar")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)

    def seleccionar_producto(self):
        """Selecciona el producto actual"""
        current_row = self.table.currentRow()
        if current_row >= 0:
            self.selected_sku = self.table.item(current_row, 0).text()
            self.accept()

    def get_selected_sku(self):
        """Retorna el SKU seleccionado"""
        return self.selected_sku