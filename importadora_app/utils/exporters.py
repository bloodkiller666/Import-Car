import pandas as pd
from datetime import datetime
import os

class ExcelExporter:
    @staticmethod
    def exportar_inventario(productos, filename=None):
        """
        Exporta el listado de productos a un archivo Excel.
        
        Args:
            productos: Lista de diccionarios con los datos de productos
            filename: Nombre del archivo (opcional)
            
        Returns:
            tuple: (success: bool, message: str, filepath: str)
        """
        try:
            if not productos:
                return False, "No hay productos para exportar", None

            # Preparar datos para exportar
            datos = []
            for producto in productos:
                datos.append({
                    'SKU': producto['sku'],
                    'Nombre': producto['nombre'],
                    'Categoría': producto.get('categoria', ''),
                    'Unidad de Medida': producto.get('unidad_medida', ''),
                    'Stock Actual': producto['stock'],
                    'Stock Mínimo': producto['stock_minimo'],
                    'Costo FOB': producto['costo_fob'],
                    'Costo Landed': producto['costo_landed'],
                    'Ubicación': producto.get('ubicacion', ''),
                    'Valor Total FOB': producto['stock'] * producto['costo_fob'],
                    'Valor Total Landed': producto['stock'] * producto['costo_landed']
                })

            df = pd.DataFrame(datos)

            # Generar nombre de archivo si no se proporciona
            if not filename:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f'inventario_{timestamp}.xlsx'

            # Guardar archivo
            filepath = os.path.abspath(filename)
            df.to_excel(filepath, index=False, sheet_name='Inventario')

            return True, f"Inventario exportado exitosamente a {filename}", filepath

        except Exception as e:
            return False, f"Error al exportar inventario: {str(e)}", None

    @staticmethod
    def exportar_kardex(movimientos, filename=None):
        """
        Exporta los movimientos de kárdex a un archivo Excel.
        
        Args:
            movimientos: Lista de diccionarios con los datos de movimientos
            filename: Nombre del archivo (opcional)
            
        Returns:
            tuple: (success: bool, message: str, filepath: str)
        """
        try:
            if not movimientos:
                return False, "No hay movimientos para exportar", None

            # Preparar datos para exportar
            datos = []
            for movimiento in movimientos:
                datos.append({
                    'ID': movimiento['id'],
                    'SKU': movimiento['sku_producto'],
                    'Producto': movimiento.get('producto_nombre', ''),
                    'Tipo Movimiento': movimiento['tipo_movimiento'],
                    'Cantidad': movimiento['cantidad'],
                    'Fecha': movimiento['fecha'],
                    'Referencia Embarque': movimiento.get('referencia_embarque', ''),
                    'Usuario': movimiento['usuario'],
                    'Observaciones': movimiento.get('observaciones', '')
                })

            df = pd.DataFrame(datos)

            # Generar nombre de archivo si no se proporciona
            if not filename:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f'kardex_{timestamp}.xlsx'

            # Guardar archivo
            filepath = os.path.abspath(filename)
            df.to_excel(filepath, index=False, sheet_name='Kárdex')

            return True, f"Kárdex exportado exitosamente a {filename}", filepath

        except Exception as e:
            return False, f"Error al exportar kárdex: {str(e)}", None

    @staticmethod
    def exportar_embarques(embarques, filename=None):
        """
        Exporta el listado de embarques a un archivo Excel.
        
        Args:
            embarques: Lista de diccionarios con los datos de embarques
            filename: Nombre del archivo (opcional)
            
        Returns:
            tuple: (success: bool, message: str, filepath: str)
        """
        try:
            if not embarques:
                return False, "No hay embarques para exportar", None

            # Preparar datos para exportar
            datos = []
            for embarque in embarques:
                total_gastos = (embarque['flete'] + embarque['seguro'] + 
                              embarque['arancel'] + embarque['gastos_aduana'])
                datos.append({
                    'ID': embarque['id'],
                    'Contenedor': embarque['numero_contenedor'],
                    'BL/AWB': embarque['bl_awb'],
                    'Proveedor': embarque['proveedor'],
                    'Puerto Origen': embarque['puerto_origen'],
                    'Puerto Destino': embarque['puerto_destino'],
                    'Flete': embarque['flete'],
                    'Seguro': embarque['seguro'],
                    'Arancel': embarque['arancel'],
                    'Gastos Aduana': embarque['gastos_aduana'],
                    'Total Gastos': total_gastos,
                    'Estado': embarque['estado'],
                    'Fecha Arribo': embarque.get('fecha_arribo', ''),
                    'Fecha Registro': embarque['fecha_registro']
                })

            df = pd.DataFrame(datos)

            # Generar nombre de archivo si no se proporciona
            if not filename:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f'embarques_{timestamp}.xlsx'

            # Guardar archivo
            filepath = os.path.abspath(filename)
            df.to_excel(filepath, index=False, sheet_name='Embarques')

            return True, f"Embarques exportados exitosamente a {filename}", filepath

        except Exception as e:
            return False, f"Error al exportar embarques: {str(e)}", None

    @staticmethod
    def exportar_landed_cost(embarque_id, datos_landed_cost, filename=None):
        """
        Exporta el detalle de landed cost de un embarque a un archivo Excel.
        
        Args:
            embarque_id: ID del embarque
            datos_landed_cost: Lista de diccionarios con el cálculo de landed cost
            filename: Nombre del archivo (opcional)
            
        Returns:
            tuple: (success: bool, message: str, filepath: str)
        """
        try:
            if not datos_landed_cost:
                return False, "No hay datos de landed cost para exportar", None

            # Preparar datos para exportar
            datos = []
            for item in datos_landed_cost:
                datos.append({
                    'SKU': item['sku'],
                    'Cantidad': item['cantidad'],
                    'Precio FOB Unitario': item['precio_fob'],
                    'Valor FOB Total': item['valor_fob_total'],
                    'Proporción FOB': f"{item['proporcion_fob']:.4%}",
                    'Gastos Asignados': item['gastos_asignados'],
                    'Costo Landed Unitario': item['costo_landed_unitario'],
                    'Costo Landed Total': item['costo_landed_total']
                })

            df = pd.DataFrame(datos)

            # Generar nombre de archivo si no se proporciona
            if not filename:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f'landed_cost_embarque_{embarque_id}_{timestamp}.xlsx'

            # Guardar archivo
            filepath = os.path.abspath(filename)
            df.to_excel(filepath, index=False, sheet_name='Landed Cost')

            return True, f"Landed cost exportado exitosamente a {filename}", filepath

        except Exception as e:
            return False, f"Error al exportar landed cost: {str(e)}", None

    @staticmethod
    def exportar_reporte_completo(productos, movimientos, embarques, filename=None):
        """
        Exporta un reporte completo con inventario, kárdex y embarques
        en diferentes hojas de un mismo archivo Excel.
        
        Args:
            productos: Lista de diccionarios con los datos de productos
            movimientos: Lista de diccionarios con los datos de movimientos
            embarques: Lista de diccionarios con los datos de embarques
            filename: Nombre del archivo (opcional)
            
        Returns:
            tuple: (success: bool, message: str, filepath: str)
        """
        try:
            # Generar nombre de archivo si no se proporciona
            if not filename:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f'reporte_completo_{timestamp}.xlsx'

            filepath = os.path.abspath(filename)

            with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
                # Exportar inventario
                if productos:
                    datos_inventario = []
                    for producto in productos:
                        datos_inventario.append({
                            'SKU': producto['sku'],
                            'Nombre': producto['nombre'],
                            'Categoría': producto.get('categoria', ''),
                            'Stock': producto['stock'],
                            'Costo FOB': producto['costo_fob'],
                            'Costo Landed': producto['costo_landed']
                        })
                    pd.DataFrame(datos_inventario).to_excel(
                        writer, index=False, sheet_name='Inventario'
                    )

                # Exportar kárdex
                if movimientos:
                    datos_kardex = []
                    for movimiento in movimientos:
                        datos_kardex.append({
                            'SKU': movimiento['sku_producto'],
                            'Tipo': movimiento['tipo_movimiento'],
                            'Cantidad': movimiento['cantidad'],
                            'Fecha': movimiento['fecha'],
                            'Referencia': movimiento.get('referencia_embarque', '')
                        })
                    pd.DataFrame(datos_kardex).to_excel(
                        writer, index=False, sheet_name='Kárdex'
                    )

                # Exportar embarques
                if embarques:
                    datos_embarques = []
                    for embarque in embarques:
                        datos_embarques.append({
                            'ID': embarque['id'],
                            'Contenedor': embarque['numero_contenedor'],
                            'BL/AWB': embarque['bl_awb'],
                            'Estado': embarque['estado'],
                            'Total Gastos': (embarque['flete'] + embarque['seguro'] + 
                                           embarque['arancel'] + embarque['gastos_aduana'])
                        })
                    pd.DataFrame(datos_embarques).to_excel(
                        writer, index=False, sheet_name='Embarques'
                    )

            return True, f"Reporte completo exportado exitosamente a {filename}", filepath

        except Exception as e:
            return False, f"Error al exportar reporte completo: {str(e)}", None