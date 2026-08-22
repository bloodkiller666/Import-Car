from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QSpinBox, QDoubleSpinBox, QPushButton, 
                             QMessageBox, QFormLayout, QComboBox)
from PyQt6.QtCore import Qt
from importadora_app.database.models import Producto

class ProductDialog(QDialog):
    def __init__(self, inventory_controller, producto=None):
        super().__init__()
        self.inventory_controller = inventory_controller
        self.producto = producto
        self.setup_ui()
        
        if producto:
            self.cargar_datos_producto()

    def setup_ui(self):
        self.setWindowTitle("Agregar/Editar Producto")
        self.setFixedWidth(400)
        
        layout = QVBoxLayout(self)
        form_layout = QFormLayout()
        self.sku_input = QLineEdit()
        self.sku_input.setPlaceholderText("Ej: PROD-001")
        if self.producto:
            self.sku_input.setEnabled(False)
        form_layout.addRow("SKU:", self.sku_input)
        
        # Nombre
        self.nombre_input = QLineEdit()
        self.nombre_input.setPlaceholderText("Nombre del producto")
        form_layout.addRow("Nombre:", self.nombre_input)
        
        # Categoría
        self.categoria_input = QComboBox()
        self.categoria_input.setEditable(True)
        self.categoria_input.addItems(["Electrónicos", "Textiles", "Hogar", "Juguetes", "Otros"])
        form_layout.addRow("Categoría:", self.categoria_input)
        
        # Unidad de medida
        self.unidad_input = QComboBox()
        self.unidad_input.addItems(["Unidad", "Par", "Caja", "Kilo", "Litro", "Metro"])
        form_layout.addRow("Unidad de Medida:", self.unidad_input)
        
        # Stock actual
        self.stock_input = QSpinBox()
        self.stock_input.setRange(0, 100000)
        self.stock_input.setValue(0)
        form_layout.addRow("Stock Actual:", self.stock_input)
        
        # Stock mínimo
        self.stock_minimo_input = QSpinBox()
        self.stock_minimo_input.setRange(0, 100000)
        self.stock_minimo_input.setValue(10)
        form_layout.addRow("Stock Mínimo:", self.stock_minimo_input)
        
        # Costo FOB
        self.costo_fob_input = QDoubleSpinBox()
        self.costo_fob_input.setRange(0, 1000000)
        self.costo_fob_input.setDecimals(2)
        self.costo_fob_input.setValue(0.00)
        form_layout.addRow("Costo FOB ($):", self.costo_fob_input)
        
        # Costo Landed
        self.costo_landed_input = QDoubleSpinBox()
        self.costo_landed_input.setRange(0, 1000000)
        self.costo_landed_input.setDecimals(2)
        self.costo_landed_input.setValue(0.00)
        form_layout.addRow("Costo Landed ($):", self.costo_landed_input)
        
        # Ubicación
        self.ubicacion_input = QLineEdit()
        self.ubicacion_input.setPlaceholderText("Ej: Pasillo A, Estante 3")
        form_layout.addRow("Ubicación:", self.ubicacion_input)
        
        layout.addLayout(form_layout)
        button_layout = QHBoxLayout()
        save_btn = QPushButton("Guardar")
        save_btn.clicked.connect(self.guardar_producto)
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

    def cargar_datos_producto(self):
        """Carga los datos del producto en el formulario"""
        self.sku_input.setText(self.producto['sku'])
        self.nombre_input.setText(self.producto['nombre'])
        
        # Cargar categoría si existe
        categoria = self.producto.get('categoria', '')
        if categoria:
            index = self.categoria_input.findText(categoria)
            if index >= 0:
                self.categoria_input.setCurrentIndex(index)
            else:
                self.categoria_input.setEditText(categoria)
        
        # Cargar unidad de medida si existe
        unidad = self.producto.get('unidad_medida', 'Unidad')
        index = self.unidad_input.findText(unidad)
        if index >= 0:
            self.unidad_input.setCurrentIndex(index)
        
        self.stock_input.setValue(self.producto['stock'])
        self.stock_minimo_input.setValue(self.producto['stock_minimo'])
        self.costo_fob_input.setValue(self.producto['costo_fob'])
        self.costo_landed_input.setValue(self.producto['costo_landed'])
        self.ubicacion_input.setText(self.producto.get('ubicacion', ''))

    def guardar_producto(self):
        """Guarda el producto (nuevo o editado)"""
        # Validar campos requeridos
        if not self.sku_input.text().strip():
            QMessageBox.warning(self, "Error", "El SKU es obligatorio")
            return
        
        if not self.nombre_input.text().strip():
            QMessageBox.warning(self, "Error", "El nombre es obligatorio")
            return
        
        try:
            # Crear objeto producto
            producto = Producto(
                sku=self.sku_input.text().strip(),
                nombre=self.nombre_input.text().strip(),
                categoria=self.categoria_input.currentText(),
                unidad_medida=self.unidad_input.currentText(),
                stock=self.stock_input.value(),
                costo_fob=self.costo_fob_input.value(),
                costo_landed=self.costo_landed_input.value(),
                stock_minimo=self.stock_minimo_input.value(),
                ubicacion=self.ubicacion_input.text().strip()
            )
            
            if self.producto:
                # Editar producto existente
                success, message = self.inventory_controller.actualizar_producto(producto)
            else:
                # Crear nuevo producto
                success, message = self.inventory_controller.agregar_producto(producto)
            
            if success:
                QMessageBox.information(self, "Éxito", message)
                self.accept()
            else:
                QMessageBox.critical(self, "Error", message)
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Error al guardar producto: {str(e)}")