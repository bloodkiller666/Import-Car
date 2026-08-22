from importadora_app.database.models import Producto, MovimientoKardex
from importadora_app.database.db_manager import DatabaseManager


class InventoryController:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def agregar_producto(self, producto):
        try:
            Producto.crear(producto, self.db_manager)
            return True, "Producto agregado exitosamente"
        except Exception as e:
            return False, f"Error al agregar producto: {str(e)}"

    def actualizar_producto(self, producto):
        try:
            Producto.actualizar(producto, self.db_manager)
            return True, "Producto actualizado exitosamente"
        except Exception as e:
            return False, f"Error al actualizar producto: {str(e)}"

    def eliminar_producto(self, sku):
        try:
            Producto.eliminar(sku, self.db_manager)
            return True, "Producto eliminado exitosamente"
        except Exception as e:
            return False, f"Error al eliminar producto: {str(e)}"

    def obtener_producto(self, sku):
        return Producto.obtener_por_sku(sku, self.db_manager)

    def listar_productos(self):
        return Producto.obtener_todos(self.db_manager)

    def buscar_productos(self, filtro):
        return Producto.buscar(filtro, self.db_manager)

    def registrar_entrada(self, sku, cantidad, referencia_embarque=None, usuario='Sistema', observaciones=None):
        try:
            producto = Producto.obtener_por_sku(sku, self.db_manager)
            if not producto:
                return False, "Producto no encontrado"

            Producto.actualizar_stock(sku, cantidad, self.db_manager)
            
            movimiento = MovimientoKardex(
                sku_producto=sku,
                tipo_movimiento='ENTRADA',
                cantidad=cantidad,
                referencia_embarque=referencia_embarque,
                usuario=usuario,
                observaciones=observaciones
            )
            MovimientoKardex.crear(movimiento, self.db_manager)
            
            return True, "Entrada registrada exitosamente"
        except Exception as e:
            return False, f"Error al registrar entrada: {str(e)}"

    def registrar_salida(self, sku, cantidad, usuario='Sistema', observaciones=None):
        try:
            producto = Producto.obtener_por_sku(sku, self.db_manager)
            if not producto:
                return False, "Producto no encontrado"

            if producto['stock'] < cantidad:
                return False, f"Stock insuficiente. Stock actual: {producto['stock']}"

            Producto.actualizar_stock(sku, -cantidad, self.db_manager)
            
            movimiento = MovimientoKardex(
                sku_producto=sku,
                tipo_movimiento='SALIDA',
                cantidad=cantidad,
                usuario=usuario,
                observaciones=observaciones
            )
            MovimientoKardex.crear(movimiento, self.db_manager)
            
            return True, "Salida registrada exitosamente"
        except Exception as e:
            return False, f"Error al registrar salida: {str(e)}"

    def registrar_ajuste(self, sku, cantidad, usuario='Sistema', observaciones=None):
        try:
            producto = Producto.obtener_por_sku(sku, self.db_manager)
            if not producto:
                return False, "Producto no encontrado"
            Producto.actualizar_stock(sku, cantidad, self.db_manager)
            
            tipo = 'AJUSTE_POSITIVO' if cantidad > 0 else 'AJUSTE_NEGATIVO'
            movimiento = MovimientoKardex(
                sku_producto=sku,
                tipo_movimiento=tipo,
                cantidad=abs(cantidad),
                usuario=usuario,
                observaciones=observaciones
            )
            MovimientoKardex.crear(movimiento, self.db_manager)
            
            return True, "Ajuste registrado exitosamente"
        except Exception as e:
            return False, f"Error al registrar ajuste: {str(e)}"

    def obtener_kardex_producto(self, sku):
        return MovimientoKardex.obtener_por_producto(sku, self.db_manager)

    def obtener_kardex_general(self):
        return MovimientoKardex.obtener_todos(self.db_manager)

    def obtener_productos_bajo_stock_minimo(self):
        productos = Producto.obtener_todos(self.db_manager)
        bajo_stock = []
        for producto in productos:
            if producto['stock'] <= producto['stock_minimo']:
                bajo_stock.append(producto)
        return bajo_stock

    def actualizar_costo_landed_producto(self, sku, costo_landed):
        try:
            Producto.actualizar_costo_landed(sku, costo_landed, self.db_manager)
            return True, "Costo landed actualizado exitosamente"
        except Exception as e:
            return False, f"Error al actualizar costo landed: {str(e)}"

    def obtener_estadisticas_inventario(self):
        productos = Producto.obtener_todos(self.db_manager)
        
        total_productos = len(productos)
        total_stock = sum(p['stock'] for p in productos)
        valor_inventario_fob = sum(p['stock'] * p['costo_fob'] for p in productos)
        valor_inventario_landed = sum(p['stock'] * p['costo_landed'] for p in productos)
        productos_bajo_minimo = len([p for p in productos if p['stock'] <= p['stock_minimo']])
        
        return {
            'total_productos': total_productos,
            'total_stock': total_stock,
            'valor_inventario_fob': valor_inventario_fob,
            'valor_inventario_landed': valor_inventario_landed,
            'productos_bajo_minimo': productos_bajo_minimo
        }