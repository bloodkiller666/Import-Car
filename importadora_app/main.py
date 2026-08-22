import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
from importadora_app.database.db_manager import DatabaseManager
from importadora_app.controllers.inventory_controller import InventoryController
from importadora_app.controllers.import_controller import ImportController
from importadora_app.views.main_window import MainWindow
from importadora_app.database.seed_data import seed_database


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    from PyQt6.QtGui import QPalette, QColor
    palette = QPalette()
    # Colores de fondo claros
    palette.setColor(QPalette.ColorRole.Window, QColor(240, 240, 240))
    palette.setColor(QPalette.ColorRole.WindowText, QColor(30, 30, 30))
    # Colores de base
    palette.setColor(QPalette.ColorRole.Base, QColor(255, 255, 255))
    palette.setColor(QPalette.ColorRole.AlternateBase, QColor(245, 245, 245))
    # Textos
    palette.setColor(QPalette.ColorRole.Text, QColor(30, 30, 30))
    palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(255, 255, 220))
    palette.setColor(QPalette.ColorRole.ToolTipText, QColor(30, 30, 30))
    # Botones
    palette.setColor(QPalette.ColorRole.Button, QColor(230, 230, 230))
    palette.setColor(QPalette.ColorRole.ButtonText, QColor(30, 30, 30))
    # Otros elementos
    palette.setColor(QPalette.ColorRole.BrightText, Qt.GlobalColor.red)
    palette.setColor(QPalette.ColorRole.Link, QColor(0, 102, 204))
    palette.setColor(QPalette.ColorRole.Highlight, QColor(76, 175, 80))
    palette.setColor(QPalette.ColorRole.HighlightedText, Qt.GlobalColor.white)
    app.setPalette(palette)
    
    # Inicializar base de datos
    print("Inicializando base de datos...")
    db_manager = DatabaseManager()
    
    # Cargar datos de prueba si es la primera vez
    print("Verificando datos de prueba...")
    seed_database(db_manager)
    
    # Inicializar controladores
    print("Inicializando controladores...")
    inventory_controller = InventoryController(db_manager)
    import_controller = ImportController(db_manager)
    
    # Crear y mostrar la ventana principal
    print("Iniciando interfaz gráfica...")
    main_window = MainWindow(inventory_controller, import_controller)
    main_window.show()
    
    print("Aplicación iniciada exitosamente.")
    
    # Ejecutar el bucle principal
    sys.exit(app.exec())

if __name__ == "__main__":
    main()