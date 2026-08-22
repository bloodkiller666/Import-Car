import sqlite3
import os
from pathlib import Path


class DatabaseManager:
    def __init__(self, db_name="importadora.db"):
        self.db_path = Path(__file__).parent.parent / db_name
        self.connection = None
        self.connect()
        self.create_tables()

    def connect(self):
        try:
            self.connection = sqlite3.connect(str(self.db_path))
            self.connection.row_factory = sqlite3.Row
            print(f"Conectado a base de datos: {self.db_path}")
        except sqlite3.Error as e:
            print(f"Error al conectar a la base de datos: {e}")

    def close(self):
        if self.connection:
            self.connection.close()
            print("Conexión cerrada")

    def create_tables(self):
        cursor = self.connection.cursor()
        
        # Tabla de productos
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            sku TEXT PRIMARY KEY,
            nombre TEXT NOT NULL,
            categoria TEXT,
            unidad_medida TEXT,
            stock INTEGER DEFAULT 0,
            costo_fob REAL DEFAULT 0,
            costo_landed REAL DEFAULT 0,
            stock_minimo INTEGER DEFAULT 0,
            ubicacion TEXT
        )
        """)
        
        # Tabla de embarques
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS embarques (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero_contenedor TEXT,
            bl_awb TEXT,
            proveedor TEXT,
            puerto_origen TEXT,
            puerto_destino TEXT,
            flete REAL DEFAULT 0,
            seguro REAL DEFAULT 0,
            arancel REAL DEFAULT 0,
            gastos_aduana REAL DEFAULT 0,
            estado TEXT DEFAULT 'Pendiente',
            fecha_arribo TEXT,
            fecha_registro TEXT DEFAULT CURRENT_TIMESTAMP
        )
        """)
        
        # Tabla de detalle de embarque
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS detalle_embarque (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            embarque_id INTEGER,
            sku_producto TEXT,
            cantidad INTEGER,
            precio_fob REAL,
            FOREIGN KEY (embarque_id) REFERENCES embarques(id),
            FOREIGN KEY (sku_producto) REFERENCES productos(sku)
        )
        """)
        
        # Tabla de movimientos de kárdex
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS movimientos_kardex (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sku_producto TEXT,
            tipo_movimiento TEXT,
            cantidad INTEGER,
            fecha TEXT DEFAULT CURRENT_TIMESTAMP,
            referencia_embarque TEXT,
            usuario TEXT DEFAULT 'Sistema',
            observaciones TEXT,
            FOREIGN KEY (sku_producto) REFERENCES productos(sku)
        )
        """)
        
        self.connection.commit()
        print("Tablas creadas exitosamente")

    def execute_query(self, query, params=None):
        cursor = self.connection.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            return cursor
        except sqlite3.Error as e:
            print(f"Error al ejecutar query: {e}")
            return None

    def fetch_all(self, query, params=None):
        cursor = self.connection.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            rows = cursor.fetchall()
            # Convert sqlite3.Row objects to dictionaries
            return [dict(row) for row in rows]
        except sqlite3.Error as e:
            print(f"Error al obtener datos: {e}")
            return []

    def fetch_one(self, query, params=None):
        cursor = self.connection.cursor()
        try:
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            row = cursor.fetchone()

            return dict(row) if row else None
        except sqlite3.Error as e:
            print(f"Error al obtener dato: {e}")
            return None