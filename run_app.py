"""
Script simplificado para ejecutar la aplicación de gestión de inventario
"""
import sys
import os

# Agregar el directorio del proyecto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from importadora_app.main import main

if __name__ == "__main__":
    main()