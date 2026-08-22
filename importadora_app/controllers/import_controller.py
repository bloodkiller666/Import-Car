from importadora_app.database.models import Embarque, DetalleEmbarque, Producto, MovimientoKardex
from importadora_app.database.db_manager import DatabaseManager


class ImportController:
    def __init__(self, db_manager):
        self.db_manager = db_manager

    def crear_embarque(self, embarque):
        try:
            Embarque.crear(embarque, self.db_manager)
            return True, "Embarque creado exitosamente"
        except Exception as e:
            return False, f"Error al crear embarque: {str(e)}"

    def actualizar_embarque(self, embarque):
        try:
            Embarque.actualizar(embarque, self.db_manager)
            return True, "Embarque actualizado exitosamente"
        except Exception as e:
            return False, f"Error al actualizar embarque: {str(e)}"

    def eliminar_embarque(self, embarque_id):
        try:
            DetalleEmbarque.eliminar_por_embarque(embarque_id, self.db_manager)
            Embarque.eliminar(embarque_id, self.db_manager)
            return True, "Embarque eliminado exitosamente"
        except Exception as e:
            return False, f"Error al eliminar embarque: {str(e)}"

    def obtener_embarque(self, embarque_id):
        return Embarque.obtener_por_id(embarque_id, self.db_manager)

    def listar_embarques(self):
        return Embarque.obtener_todos(self.db_manager)

    def agregar_producto_embarque(self, detalle):
        try:
            DetalleEmbarque.crear(detalle, self.db_manager)
            return True, "Producto agregado al embarque exitosamente"
        except Exception as e:
            return False, f"Error al agregar producto al embarque: {str(e)}"

    def obtener_detalle_embarque(self, embarque_id):
        return DetalleEmbarque.obtener_por_embarque(embarque_id, self.db_manager)

    def calcular_landed_cost_por_valor_fob(self, embarque_id):
        """
        Calcula el landed cost prorrateando los gastos de importación
        basado en el valor FOB de cada producto en el embarque.
        """
        try:
            embarque = Embarque.obtener_por_id(embarque_id, self.db_manager)
            if not embarque:
                return False, "Embarque no encontrado"

            detalles = DetalleEmbarque.obtener_por_embarque(embarque_id, self.db_manager)
            if not detalles:
                return False, "El embarque no tiene productos asociados"

            # Calcular total de gastos de importación
            total_gastos = embarque['flete'] + embarque['seguro'] + embarque['arancel'] + embarque['gastos_aduana']
            
            # Calcular valor FOB total del embarque
            valor_fob_total = sum(detalle['cantidad'] * detalle['precio_fob'] for detalle in detalles)
            
            if valor_fob_total == 0:
                return False, "El valor FOB total del embarque es 0"

            # Calcular landed cost para cada producto
            resultados = []
            for detalle in detalles:
                valor_fob_producto = detalle['cantidad'] * detalle['precio_fob']
                proporcion_fob = valor_fob_producto / valor_fob_total
                gastos_asignados = total_gastos * proporcion_fob
                
                costo_landed_unitario = detalle['precio_fob'] + (gastos_asignados / detalle['cantidad'])
                
                resultados.append({
                    'sku': detalle['sku_producto'],
                    'cantidad': detalle['cantidad'],
                    'precio_fob': detalle['precio_fob'],
                    'valor_fob_total': valor_fob_producto,
                    'proporcion_fob': proporcion_fob,
                    'gastos_asignados': gastos_asignados,
                    'costo_landed_unitario': costo_landed_unitario,
                    'costo_landed_total': costo_landed_unitario * detalle['cantidad']
                })

            return True, resultados

        except Exception as e:
            return False, f"Error al calcular landed cost: {str(e)}"

    def procesar_landed_cost(self, embarque_id, usuario='Sistema'):
        """
        Procesa el landed cost calculado y actualiza los productos
        con el nuevo costo landed y registra los movimientos de kárdex.
        """
        try:
            embarque = Embarque.obtener_por_id(embarque_id, self.db_manager)
            if not embarque:
                return False, "Embarque no encontrado"

            # Calcular landed cost
            success, resultado = self.calcular_landed_cost_por_valor_fob(embarque_id)
            if not success:
                return False, resultado

            referencia = f"EMB-{embarque['id']}-{embarque['numero_contenedor']}"

            # Actualizar cada producto y registrar movimientos
            for item in resultado:
                sku = item['sku']
                cantidad = item['cantidad']
                costo_landed = item['costo_landed_unitario']

                # Actualizar costo landed del producto
                Producto.actualizar_costo_landed(sku, costo_landed, self.db_manager)

                # Registrar entrada en kárdex
                self._registrar_entrada_importacion(sku, cantidad, referencia, usuario)

            # Actualizar estado del embarque
            embarque_actualizado = Embarque(
                id=embarque['id'],
                numero_contenedor=embarque['numero_contenedor'],
                bl_awb=embarque['bl_awb'],
                proveedor=embarque['proveedor'],
                puerto_origen=embarque['puerto_origen'],
                puerto_destino=embarque['puerto_destino'],
                flete=embarque['flete'],
                seguro=embarque['seguro'],
                arancel=embarque['arancel'],
                gastos_aduana=embarque['gastos_aduana'],
                estado='Procesado',
                fecha_arribo=embarque['fecha_arribo']
            )
            Embarque.actualizar(embarque_actualizado, self.db_manager)

            return True, {
                'mensaje': 'Landed cost procesado exitosamente',
                'detalle': resultado,
                'referencia': referencia
            }

        except Exception as e:
            return False, f"Error al procesar landed cost: {str(e)}"

    def _registrar_entrada_importacion(self, sku, cantidad, referencia, usuario):
        """Método privado para registrar entrada de importación"""
        producto = Producto.obtener_por_sku(sku, self.db_manager)
        if producto:
            Producto.actualizar_stock(sku, cantidad, self.db_manager)
            
            movimiento = MovimientoKardex(
                sku_producto=sku,
                tipo_movimiento='ENTRADA_IMPORTACION',
                cantidad=cantidad,
                referencia_embarque=referencia,
                usuario=usuario,
                observaciones='Entrada por importación con landed cost calculado'
            )
            MovimientoKardex.crear(movimiento, self.db_manager)

    def obtener_resumen_embarque(self, embarque_id):
        """Obtiene un resumen completo del embarque con su landed cost calculado"""
        try:
            embarque = Embarque.obtener_por_id(embarque_id, self.db_manager)
            if not embarque:
                return None

            detalles = DetalleEmbarque.obtener_por_embarque(embarque_id, self.db_manager)
            
            total_gastos = embarque['flete'] + embarque['seguro'] + embarque['arancel'] + embarque['gastos_aduana']
            valor_fob_total = sum(d['cantidad'] * d['precio_fob'] for d in detalles)
            total_unidades = sum(d['cantidad'] for d in detalles)

            return {
                'embarque': dict(embarque),
                'detalles': [dict(d) for d in detalles],
                'resumen': {
                    'total_gastos': total_gastos,
                    'valor_fob_total': valor_fob_total,
                    'total_unidades': total_unidades,
                    'costo_total_embarque': valor_fob_total + total_gastos
                }
            }

        except Exception as e:
            print(f"Error al obtener resumen de embarque: {str(e)}")
            return None

    def obtener_estadisticas_importaciones(self):
        """Obtiene estadísticas generales de importaciones"""
        try:
            embarques = Embarque.obtener_todos(self.db_manager)
            
            total_embarques = len(embarques)
            embarques_procesados = len([e for e in embarques if e['estado'] == 'Procesado'])
            embarques_pendientes = total_embarques - embarques_procesados
            total_gastos = sum(e['flete'] + e['seguro'] + e['arancel'] + e['gastos_aduana'] for e in embarques)
            
            return {
                'total_embarques': total_embarques,
                'embarques_procesados': embarques_procesados,
                'embarques_pendientes': embarques_pendientes,
                'total_gastos_importacion': total_gastos
            }

        except Exception as e:
            print(f"Error al obtener estadísticas de importaciones: {str(e)}")
            return {}