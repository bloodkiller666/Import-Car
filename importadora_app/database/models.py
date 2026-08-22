from datetime import datetime
from importadora_app.database.db_manager import DatabaseManager

class Producto:
    def __init__(self, sku, nombre, categoria=None, unidad_medida=None, stock=0, 
                 costo_fob=0, costo_landed=0, stock_minimo=0, ubicacion=None):
        self.sku = sku
        self.nombre = nombre
        self.categoria = categoria
        self.unidad_medida = unidad_medida
        self.stock = stock
        self.costo_fob = costo_fob
        self.costo_landed = costo_landed
        self.stock_minimo = stock_minimo
        self.ubicacion = ubicacion

    @staticmethod
    def crear(producto, db_manager):
        query = """
        INSERT INTO productos (sku, nombre, categoria, unidad_medida, stock, 
                              costo_fob, costo_landed, stock_minimo, ubicacion)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (producto.sku, producto.nombre, producto.categoria, 
                 producto.unidad_medida, producto.stock, producto.costo_fob,
                 producto.costo_landed, producto.stock_minimo, producto.ubicacion)
        return db_manager.execute_query(query, params)

    @staticmethod
    def actualizar(producto, db_manager):
        query = """
        UPDATE productos 
        SET nombre=?, categoria=?, unidad_medida=?, stock=?, costo_fob=?, 
            costo_landed=?, stock_minimo=?, ubicacion=?
        WHERE sku=?
        """
        params = (producto.nombre, producto.categoria, producto.unidad_medida,
                 producto.stock, producto.costo_fob, producto.costo_landed,
                 producto.stock_minimo, producto.ubicacion, producto.sku)
        return db_manager.execute_query(query, params)

    @staticmethod
    def obtener_todos(db_manager):
        query = "SELECT * FROM productos ORDER BY nombre"
        return db_manager.fetch_all(query)

    @staticmethod
    def obtener_por_sku(sku, db_manager):
        query = "SELECT * FROM productos WHERE sku = ?"
        return db_manager.fetch_one(query, (sku,))

    @staticmethod
    def buscar(filtro, db_manager):
        query = """
        SELECT * FROM productos 
        WHERE sku LIKE ? OR nombre LIKE ? OR categoria LIKE ?
        ORDER BY nombre
        """
        filtro_param = f"%{filtro}%"
        return db_manager.fetch_all(query, (filtro_param, filtro_param, filtro_param))

    @staticmethod
    def eliminar(sku, db_manager):
        query = "DELETE FROM productos WHERE sku = ?"
        return db_manager.execute_query(query, (sku,))

    @staticmethod
    def actualizar_stock(sku, cantidad, db_manager):
        query = "UPDATE productos SET stock = stock + ? WHERE sku = ?"
        return db_manager.execute_query(query, (cantidad, sku))

    @staticmethod
    def actualizar_costo_landed(sku, costo_landed, db_manager):
        query = "UPDATE productos SET costo_landed = ? WHERE sku = ?"
        return db_manager.execute_query(query, (costo_landed, sku))


class Embarque:
    def __init__(self, id=None, numero_contenedor=None, bl_awb=None, proveedor=None,
                 puerto_origen=None, puerto_destino=None, flete=0, seguro=0, 
                 arancel=0, gastos_aduana=0, estado='Pendiente', fecha_arribo=None):
        self.id = id
        self.numero_contenedor = numero_contenedor
        self.bl_awb = bl_awb
        self.proveedor = proveedor
        self.puerto_origen = puerto_origen
        self.puerto_destino = puerto_destino
        self.flete = flete
        self.seguro = seguro
        self.arancel = arancel
        self.gastos_aduana = gastos_aduana
        self.estado = estado
        self.fecha_arribo = fecha_arribo

    @staticmethod
    def crear(embarque, db_manager):
        query = """
        INSERT INTO embarques (numero_contenedor, bl_awb, proveedor, puerto_origen, 
                              puerto_destino, flete, seguro, arancel, gastos_aduana, 
                              estado, fecha_arribo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        params = (embarque.numero_contenedor, embarque.bl_awb, embarque.proveedor,
                 embarque.puerto_origen, embarque.puerto_destino, embarque.flete,
                 embarque.seguro, embarque.arancel, embarque.gastos_aduana,
                 embarque.estado, embarque.fecha_arribo)
        return db_manager.execute_query(query, params)

    @staticmethod
    def actualizar(embarque, db_manager):
        query = """
        UPDATE embarques 
        SET numero_contenedor=?, bl_awb=?, proveedor=?, puerto_origen=?, 
            puerto_destino=?, flete=?, seguro=?, arancel=?, gastos_aduana=?, 
            estado=?, fecha_arribo=?
        WHERE id=?
        """
        params = (embarque.numero_contenedor, embarque.bl_awb, embarque.proveedor,
                 embarque.puerto_origen, embarque.puerto_destino, embarque.flete,
                 embarque.seguro, embarque.arancel, embarque.gastos_aduana,
                 embarque.estado, embarque.fecha_arribo, embarque.id)
        return db_manager.execute_query(query, params)

    @staticmethod
    def obtener_todos(db_manager):
        query = "SELECT * FROM embarques ORDER BY fecha_registro DESC"
        return db_manager.fetch_all(query)

    @staticmethod
    def obtener_por_id(id, db_manager):
        query = "SELECT * FROM embarques WHERE id = ?"
        return db_manager.fetch_one(query, (id,))

    @staticmethod
    def obtener_por_contenedor(contenedor, db_manager):
        query = "SELECT * FROM embarques WHERE numero_contenedor = ?"
        return db_manager.fetch_one(query, (contenedor,))

    @staticmethod
    def eliminar(id, db_manager):
        query = "DELETE FROM embarques WHERE id = ?"
        return db_manager.execute_query(query, (id,))

    def obtener_total_gastos(self):
        return self.flete + self.seguro + self.arancel + self.gastos_aduana


class DetalleEmbarque:
    def __init__(self, id=None, embarque_id=None, sku_producto=None, cantidad=0, precio_fob=0):
        self.id = id
        self.embarque_id = embarque_id
        self.sku_producto = sku_producto
        self.cantidad = cantidad
        self.precio_fob = precio_fob

    @staticmethod
    def crear(detalle, db_manager):
        query = """
        INSERT INTO detalle_embarque (embarque_id, sku_producto, cantidad, precio_fob)
        VALUES (?, ?, ?, ?)
        """
        params = (detalle.embarque_id, detalle.sku_producto, detalle.cantidad, detalle.precio_fob)
        return db_manager.execute_query(query, params)

    @staticmethod
    def obtener_por_embarque(embarque_id, db_manager):
        query = """
        SELECT de.*, p.nombre as producto_nombre 
        FROM detalle_embarque de
        JOIN productos p ON de.sku_producto = p.sku
        WHERE de.embarque_id = ?
        """
        return db_manager.fetch_all(query, (embarque_id,))

    @staticmethod
    def eliminar_por_embarque(embarque_id, db_manager):
        query = "DELETE FROM detalle_embarque WHERE embarque_id = ?"
        return db_manager.execute_query(query, (embarque_id,))


class MovimientoKardex:
    def __init__(self, id=None, sku_producto=None, tipo_movimiento=None, cantidad=0,
                 fecha=None, referencia_embarque=None, usuario='Sistema', observaciones=None):
        self.id = id
        self.sku_producto = sku_producto
        self.tipo_movimiento = tipo_movimiento
        self.cantidad = cantidad
        self.fecha = fecha or datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.referencia_embarque = referencia_embarque
        self.usuario = usuario
        self.observaciones = observaciones

    @staticmethod
    def crear(movimiento, db_manager):
        query = """
        INSERT INTO movimientos_kardex (sku_producto, tipo_movimiento, cantidad, 
                                       fecha, referencia_embarque, usuario, observaciones)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        params = (movimiento.sku_producto, movimiento.tipo_movimiento, movimiento.cantidad,
                 movimiento.fecha, movimiento.referencia_embarque, movimiento.usuario,
                 movimiento.observaciones)
        return db_manager.execute_query(query, params)

    @staticmethod
    def obtener_por_producto(sku, db_manager):
        query = """
        SELECT mk.*, p.nombre as producto_nombre 
        FROM movimientos_kardex mk
        JOIN productos p ON mk.sku_producto = p.sku
        WHERE mk.sku_producto = ?
        ORDER BY mk.fecha DESC
        """
        return db_manager.fetch_all(query, (sku,))

    @staticmethod
    def obtener_todos(db_manager):
        query = """
        SELECT mk.*, p.nombre as producto_nombre 
        FROM movimientos_kardex mk
        JOIN productos p ON mk.sku_producto = p.sku
        ORDER BY mk.fecha DESC
        """
        return db_manager.fetch_all(query)

    @staticmethod
    def obtener_por_embarque(referencia_embarque, db_manager):
        query = """
        SELECT mk.*, p.nombre as producto_nombre 
        FROM movimientos_kardex mk
        JOIN productos p ON mk.sku_producto = p.sku
        WHERE mk.referencia_embarque = ?
        ORDER BY mk.fecha DESC
        """
        return db_manager.fetch_all(query, (referencia_embarque,))