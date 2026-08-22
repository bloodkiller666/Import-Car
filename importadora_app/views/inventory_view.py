from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, 
                             QTableWidgetItem, QPushButton, QLineEdit, QLabel, 
                             QHeaderView, QMessageBox, QComboBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor
from importadora_app.database.models import Producto
from importadora_app.utils.exporters import ExcelExporter
from importadora_app.views.dialogs.product_dialog import ProductDialog

class InventoryView(QWidget):
    def __init__(self, inventory_controller):
        super().__init__()
        self.inventory_controller = inventory_controller
        self.setup_ui()
        self.cargar_datos()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        
        # Header con título y botones de acción
        header_layout = QHBoxLayout()
        
        title_label = QLabel("Gestión de Inventario")
        title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #2c3e50;")
        header_layout.addWidget(title_label)
        
        header_layout.addStretch()
        
        # Botones de acción
        add_btn = QPushButton("➕ Agregar Producto")
        add_btn.clicked.connect(self.agregar_producto)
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
        self.search_input.setPlaceholderText("Buscar por SKU, nombre o categoría...")
        self.search_input.textChanged.connect(self.filtrar_productos)
        search_layout.addWidget(self.search_input)
        
        filter_label = QLabel("Filtrar por:")
        search_layout.addWidget(filter_label)
        
        self.category_filter = QComboBox()
        self.category_filter.addItem("Todas las categorías")
        self.category_filter.currentTextChanged.connect(self.filtrar_productos)
        search_layout.addWidget(self.category_filter)
        
        layout.addLayout(search_layout)
        
        # Tabla de productos
        self.table = QTableWidget()
        self.table.setColumnCount(11)
        self.table.setHorizontalHeaderLabels([
            "SKU", "Nombre", "Categoría", "Unidad", "Stock", 
            "Stock Mínimo", "Costo FOB", "Costo Landed", 
            "Ubicación", "Valor Total", "Acciones"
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
        """Carga todos los productos en la tabla"""
        try:
            productos = self.inventory_controller.listar_productos()
            self.actualizar_tabla(productos)
            self.actualizar_categorias(productos)
            self.status_label.setText(f"Mostrando {len(productos)} productos")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al cargar productos: {str(e)}")

    def actualizar_tabla(self, productos):
        """Actualiza la tabla con los productos proporcionados"""
        self.table.setRowCount(0)
        
        for row, producto in enumerate(productos):
            self.table.insertRow(row)
            
            # SKU
            self.table.setItem(row, 0, QTableWidgetItem(producto['sku']))
            
            # Nombre
            self.table.setItem(row, 1, QTableWidgetItem(producto['nombre']))
            
            # Categoría
            self.table.setItem(row, 2, QTableWidgetItem(producto.get('categoria', '')))
            
            # Unidad de medida
            self.table.setItem(row, 3, QTableWidgetItem(producto.get('unidad_medida', '')))
            
            # Stock
            stock_item = QTableWidgetItem(str(producto['stock']))
            if producto['stock'] <= producto['stock_minimo']:
                stock_item.setBackground(QColor(255, 235, 59))  # Amarillo más suave
                stock_item.setForeground(QColor(211, 47, 47))    # Texto rojo oscuro
            self.table.setItem(row, 4, stock_item)
            
            # Stock mínimo
            self.table.setItem(row, 5, QTableWidgetItem(str(producto['stock_minimo'])))
            
            # Costo FOB
            self.table.setItem(row, 6, QTableWidgetItem(f"${producto['costo_fob']:.2f}"))
            
            # Costo Landed
            self.table.setItem(row, 7, QTableWidgetItem(f"${producto['costo_landed']:.2f}"))
            
            # Ubicación
            self.table.setItem(row, 8, QTableWidgetItem(producto.get('ubicacion', '')))
            
            # Valor total
            valor_total = producto['stock'] * producto['costo_landed']
            self.table.setItem(row, 9, QTableWidgetItem(f"${valor_total:.2f}"))
            
            # Botones de acción
            actions_widget = QWidget()
            actions_layout = QHBoxLayout(actions_widget)
            actions_layout.setContentsMargins(2, 2, 2, 2)
            
            edit_btn = QPushButton("✏️")
            edit_btn.setToolTip("Editar producto")
            edit_btn.clicked.connect(lambda checked, sku=producto['sku']: self.editar_producto(sku))
            edit_btn.setStyleSheet("width: 30px; height: 25px;")
            actions_layout.addWidget(edit_btn)
            
            delete_btn = QPushButton("🗑️")
            delete_btn.setToolTip("Eliminar producto")
            delete_btn.clicked.connect(lambda checked, sku=producto['sku']: self.eliminar_producto(sku))
            delete_btn.setStyleSheet("width: 30px; height: 25px;")
            actions_layout.addWidget(delete_btn)
            
            self.table.setCellWidget(row, 10, actions_widget)

    def actualizar_categorias(self, productos):
        """Actualiza el combo box de categorías"""
        categorias = set()
        for producto in productos:
            if producto.get('categoria'):
                categorias.add(producto['categoria'])
        
        current_filter = self.category_filter.currentText()
        self.category_filter.clear()
        self.category_filter.addItem("Todas las categorías")
        
        for categoria in sorted(categorias):
            self.category_filter.addItem(categoria)
        
        # Restaurar selección si existe
        index = self.category_filter.findText(current_filter)
        if index >= 0:
            self.category_filter.setCurrentIndex(index)

    def filtrar_productos(self):
        """Filtra los productos según el texto de búsqueda y categoría"""
        texto_busqueda = self.search_input.text().lower()
        categoria_filtro = self.category_filter.currentText()
        
        productos = self.inventory_controller.listar_productos()
        
        productos_filtrados = []
        for producto in productos:
            coincide_busqueda = (
                texto_busqueda in producto['sku'].lower() or
                texto_busqueda in producto['nombre'].lower() or
                texto_busqueda in producto.get('categoria', '').lower()
            )
            
            coincide_categoria = (
                categoria_filtro == "Todas las categorías" or
                producto.get('categoria') == categoria_filtro
            )
            
            if coincide_busqueda and coincide_categoria:
                productos_filtrados.append(producto)
        
        self.actualizar_tabla(productos_filtrados)
        self.status_label.setText(f"Mostrando {len(productos_filtrados)} productos (filtrados)")

    def agregar_producto(self):
        """Abre el diálogo para agregar un nuevo producto"""
        dialog = ProductDialog(self.inventory_controller)
        if dialog.exec():
            self.cargar_datos()

    def editar_producto(self, sku):
        """Abre el diálogo para editar un producto existente"""
        producto = self.inventory_controller.obtener_producto(sku)
        if producto:
            dialog = ProductDialog(self.inventory_controller, producto)
            if dialog.exec():
                self.cargar_datos()
        else:
            QMessageBox.warning(self, "Error", "Producto no encontrado")

    def eliminar_producto(self, sku):
        """Elimina un producto después de confirmación"""
        reply = QMessageBox.question(
            self, 'Confirmar Eliminación',
            f'¿Está seguro de que desea eliminar el producto {sku}?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            success, message = self.inventory_controller.eliminar_producto(sku)
            if success:
                QMessageBox.information(self, "Éxito", message)
                self.cargar_datos()
            else:
                QMessageBox.critical(self, "Error", message)

    def exportar_excel(self):
        """Exporta el inventario actual a Excel"""
        try:
            productos = self.inventory_controller.listar_productos()
            success, message, filepath = ExcelExporter.exportar_inventario(productos)
            
            if success:
                QMessageBox.information(self, "Éxito", message)
            else:
                QMessageBox.warning(self, "Advertencia", message)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al exportar: {str(e)}")