from importadora_app.database.models import Producto, Embarque, DetalleEmbarque

def seed_database(db_manager):
    """Carga datos de prueba en la base de datos si está vacía"""
    
    # Verificar si ya hay productos
    productos_existentes = Producto.obtener_todos(db_manager)
    
    if len(productos_existentes) > 0:
        print("La base de datos ya contiene datos. No se cargarán datos de prueba.")
        return
    
    print("Cargando datos de prueba...")
    
    # Crear productos de prueba
    productos_prueba = [
        Producto(
            sku="ELEC-001",
            nombre="Televisor LED 55 pulgadas",
            categoria="Electrónicos",
            unidad_medida="Unidad",
            stock=50,
            costo_fob=350.00,
            costo_landed=0.00,
            stock_minimo=10,
            ubicacion="Pasillo A, Estante 1"
        ),
        Producto(
            sku="ELEC-002",
            nombre="Laptop Gamer i7",
            categoria="Electrónicos",
            unidad_medida="Unidad",
            stock=30,
            costo_fob=800.00,
            costo_landed=0.00,
            stock_minimo=5,
            ubicacion="Pasillo A, Estante 2"
        ),
        Producto(
            sku="TEXT-001",
            nombre="Camiseta Algodón Premium",
            categoria="Textiles",
            unidad_medida="Unidad",
            stock=200,
            costo_fob=15.00,
            costo_landed=0.00,
            stock_minimo=50,
            ubicacion="Pasillo B, Estante 1"
        ),
        Producto(
            sku="TEXT-002",
            nombre="Pantalón Jeans Clásico",
            categoria="Textiles",
            unidad_medida="Unidad",
            stock=150,
            costo_fob=25.00,
            costo_landed=0.00,
            stock_minimo=30,
            ubicacion="Pasillo B, Estante 2"
        ),
        Producto(
            sku="HOG-001",
            nombre="Licuadora Profesional",
            categoria="Hogar",
            unidad_medida="Unidad",
            stock=40,
            costo_fob=45.00,
            costo_landed=0.00,
            stock_minimo=10,
            ubicacion="Pasillo C, Estante 1"
        ),
        Producto(
            sku="HOG-002",
            nombre="Juego de Ollas Acero",
            categoria="Hogar",
            unidad_medida="Caja",
            stock=25,
            costo_fob=85.00,
            costo_landed=0.00,
            stock_minimo=8,
            ubicacion="Pasillo C, Estante 2"
        ),
        Producto(
            sku="JUG-001",
            nombre="Set de Bloques Constructor",
            categoria="Juguetes",
            unidad_medida="Caja",
            stock=60,
            costo_fob=30.00,
            costo_landed=0.00,
            stock_minimo=15,
            ubicacion="Pasillo D, Estante 1"
        ),
        Producto(
            sku="JUG-002",
            nombre="Muñeca Interactiva",
            categoria="Juguetes",
            unidad_medida="Unidad",
            stock=35,
            costo_fob=40.00,
            costo_landed=0.00,
            stock_minimo=10,
            ubicacion="Pasillo D, Estante 2"
        )
    ]
    
    # Insertar productos
    for producto in productos_prueba:
        try:
            Producto.crear(producto, db_manager)
            print(f"Producto creado: {producto.sku} - {producto.nombre}")
        except Exception as e:
            print(f"Error al crear producto {producto.sku}: {e}")
    
    # Crear embarques de prueba
    embarque1 = Embarque(
        numero_contenedor="MSCU1234567",
        bl_awb="1234567890",
        proveedor="TechMaster International",
        puerto_origen="Shanghai",
        puerto_destino="Valparaíso",
        flete=2500.00,
        seguro=300.00,
        arancel=1500.00,
        gastos_aduana=400.00,
        estado="Pendiente",
        fecha_arribo="2024-01-15"
    )
    
    Embarque.crear(embarque1, db_manager)
    print(f"Embarque creado: {embarque1.numero_contenedor}")
    
    # Obtener el ID del embarque creado
    embarques = Embarque.obtener_todos(db_manager)
    embarque1_id = embarques[0]['id']
    
    # Agregar detalles al primer embarque
    detalles_embarque1 = [
        DetalleEmbarque(
            embarque_id=embarque1_id,
            sku_producto="ELEC-001",
            cantidad=20,
            precio_fob=350.00
        ),
        DetalleEmbarque(
            embarque_id=embarque1_id,
            sku_producto="ELEC-002",
            cantidad=15,
            precio_fob=800.00
        ),
        DetalleEmbarque(
            embarque_id=embarque1_id,
            sku_producto="HOG-001",
            cantidad=25,
            precio_fob=45.00
        )
    ]
    
    for detalle in detalles_embarque1:
        try:
            DetalleEmbarque.crear(detalle, db_manager)
            print(f"Detalle agregado al embarque: {detalle.sku_producto}")
        except Exception as e:
            print(f"Error al agregar detalle {detalle.sku_producto}: {e}")
    
    # Crear segundo embarque
    embarque2 = Embarque(
        numero_contenedor="HAPQ9876543",
        bl_awb="0987654321",
        proveedor="TextileWorld Corp",
        puerto_origen="Ningbo",
        puerto_destino="San Antonio",
        flete=1800.00,
        seguro=250.00,
        arancel=1200.00,
        gastos_aduana=350.00,
        estado="Pendiente",
        fecha_arribo="2024-02-20"
    )
    
    Embarque.crear(embarque2, db_manager)
    print(f"Embarque creado: {embarque2.numero_contenedor}")
    
    # Obtener el ID del segundo embarque
    embarques = Embarque.obtener_todos(db_manager)
    embarque2_id = embarques[1]['id']
    
    # Agregar detalles al segundo embarque
    detalles_embarque2 = [
        DetalleEmbarque(
            embarque_id=embarque2_id,
            sku_producto="TEXT-001",
            cantidad=100,
            precio_fob=15.00
        ),
        DetalleEmbarque(
            embarque_id=embarque2_id,
            sku_producto="TEXT-002",
            cantidad=75,
            precio_fob=25.00
        ),
        DetalleEmbarque(
            embarque_id=embarque2_id,
            sku_producto="JUG-001",
            cantidad=30,
            precio_fob=30.00
        )
    ]
    
    for detalle in detalles_embarque2:
        try:
            DetalleEmbarque.crear(detalle, db_manager)
            print(f"Detalle agregado al embarque: {detalle.sku_producto}")
        except Exception as e:
            print(f"Error al agregar detalle {detalle.sku_producto}: {e}")
    
    print("Datos de prueba cargados exitosamente.")
    print(f"Total productos: {len(productos_prueba)}")
    print(f"Total embarques: 2")
    print(f"Total detalles embarque 1: {len(detalles_embarque1)}")
    print(f"Total detalles embarque 2: {len(detalles_embarque2)}")