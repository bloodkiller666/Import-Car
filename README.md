# 🚢 Sistema de Gestión de Inventario para Importadora Logística

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.6.1-green.svg)](https://pypi.org/project/PyQt6/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)](https://github.com/)

> Sistema completo de gestión de inventario diseñado específicamente para importadoras logísticas, con funcionalidades avanzadas de cálculo de costo desembarcado (Landed Cost), control de kárdex y gestión de embarques internacionales.

![Dashboard Preview](https://via.placeholder.com/800x400/1976D2/FFFFFF?text=Dashboard+Preview)

## 🌟 Características Principales

### 📦 Gestión de Embarques e Importaciones
- ✅ Registro completo de expedientes de importación
- ✅ Tracking de contenedores y documentos BL/AWB
- ✅ Gestión de proveedores internacionales
- ✅ Control de puertos de origen y destino
- ✅ Registro de costos de importación (flete, seguro, aranceles, gastos aduana)

### 💰 Cálculo de Costo Desembarcado (Landed Cost)
- ✅ Cálculo automático del costo real puesto en almacén
- ✅ Prorrateo de gastos de importación basado en valor FOB
- ✅ Distribución proporcional de costos entre productos
- ✅ Actualización automática de costos en inventario

### 📊 Control de Inventario y Kárdex
- ✅ Gestión completa de productos (SKU, descripciones, categorías)
- ✅ Control de stock con alertas de stock mínimo
- ✅ Trazabilidad completa de movimientos
- ✅ Registro de entradas, salidas y ajustes
- ✅ Control de ubicaciones en almacén

### 🖥️ Interfaz Gráfica Moderna (PyQt6)
- ✅ Dashboard con estadísticas en tiempo real
- ✅ Tablas interactivas con filtros avanzados
- ✅ Diálogos modales para entrada de datos
- ✅ Navegación por pestañas intuitiva
- ✅ Diseño Material Design responsivo

### 📈 Reportes y Exportación
- ✅ Exportación a Excel de inventario
- ✅ Exportación de kárdex de movimientos
- ✅ Reportes de embarques
- ✅ Reportes de landed cost detallados
- ✅ Reportes completos multi-hoja

## 🏗️ Arquitectura del Proyecto

```
importadora_app/
│
├── 📁 database/
│   ├── __init__.py
│   ├── db_manager.py        # Conexión a SQLite y gestión de tablas
│   ├── models.py            # Modelos de datos y consultas SQL
│   └── seed_data.py         # Datos de prueba iniciales
│
├── 📁 controllers/
│   ├── __init__.py
│   ├── inventory_controller.py # Lógica de negocio de inventario
│   └── import_controller.py    # Lógica de cálculo de Landed Cost
│
├── 📁 views/
│   ├── __init__.py
│   ├── main_window.py          # Ventana principal
│   ├── dashboard_view.py       # Dashboard con estadísticas
│   ├── inventory_view.py       # Vista de gestión de inventario
│   ├── import_view.py          # Vista de gestión de importaciones
│   ├── kardex_view.py          # Vista de movimientos de kárdex
│   └── 📁 dialogs/
│       ├── __init__.py
│       ├── product_dialog.py           # Formulario de productos
│       ├── shipment_dialog.py          # Formulario de embarques
│       └── shipment_detail_dialog.py   # Detalles de embarque
│
├── 📁 utils/
│   ├── __init__.py
│   └── exporters.py            # Funciones de exportación a Excel
│
├── __init__.py
├── main.py                     # Punto de entrada principal
└── requirements.txt            # Dependencias del proyecto
```

## 🚀 Instalación y Configuración

### Requisitos Previos
- **Python 3.8+** - [Descargar Python](https://www.python.org/downloads/)
- **pip** - Gestor de paquetes de Python (incluido con Python)

### Pasos de Instalación

1. **Clonar el repositorio**
   ```bash
   git clone https://github.com/tu-usuario/importadora-logistica.git
   cd importadora-logistica
   ```

2. **Crear entorno virtual (recomendado)**
   ```bash
   python -m venv venv
   
   # En Windows:
   venv\Scripts\activate
   
   # En macOS/Linux:
   source venv/bin/activate
   ```

3. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

## 🎮 Uso de la Aplicación

### Ejecutar la Aplicación

**Opción 1: Usando el script simplificado**
```bash
python run_app.py
```

**Opción 2: Ejecución directa**
```bash
python -m importadora_app.main
```

### Primer Inicio

Al iniciar la aplicación por primera vez:
1. ✅ Se creará automáticamente la base de datos SQLite
2. ✅ Se cargarán 8 productos de prueba
3. ✅ Se crearán 2 embarques de ejemplo con sus detalles
4. ✅ El sistema estará listo para usar inmediatamente

### Navegación por la Aplicación

#### 📊 Dashboard
- Vista general de estadísticas de inventario
- Resumen de importaciones y embarques
- Alertas de stock bajo mínimo
- Acciones rápidas

#### 📦 Inventario
- Tabla completa de productos
- Búsqueda por SKU, nombre o categoría
- Filtros por categoría
- CRUD completo de productos
- Exportación a Excel

#### 🚢 Importaciones
- Gestión de embarques internacionales
- Registro de costos de importación
- Cálculo de landed cost
- Procesamiento automático de costos
- Exportación de reportes

#### 📋 Kárdex
- Historial completo de movimientos
- Filtros por producto, tipo y fecha
- Trazabilidad de stock
- Exportación de movimientos

## 📊 Funcionalidades Detalladas

### 🧮 Cálculo de Landed Cost

El sistema calcula automáticamente el costo desembarcado mediante:

1. **Recopilación de costos de importación:**
   - Flete internacional
   - Seguro de mercancía
   - Aranceles y advalorem
   - Gastos operativos de aduana

2. **Cálculo de proporciones:**
   - Basado en valor FOB de cada producto
   - Distribución proporcional justa
   - Consideración de cantidades

3. **Actualización de costos:**
   - Costo landed unitario por producto
   - Actualización automática de inventario
   - Registro en kárdex

### 📦 Gestión de Stock

- **Alertas automáticas:** Productos bajo stock mínimo resaltados
- **Movimientos registrados:** Cada entrada/salida queda documentada
- **Trazabilidad completa:** Historial de movimientos por producto
- **Control de ubicaciones:** Gestión de posiciones en almacén

## 🔧 Configuración

### Base de Datos

El sistema utiliza SQLite por defecto. La base de datos se crea automáticamente en:
```
importadora_app/importadora.db
```

### Personalización

Puedes modificar los datos de prueba en `database/seed_data.py` para ajustarlos a tus necesidades.

## 📈 Datos de Prueba Incluidos

### Productos (8 unidades)
- **Electrónicos:** Televisores, Laptops
- **Textiles:** Camisetas, Pantalones
- **Hogar:** Licuadoras, Juegos de ollas
- **Juguetes:** Bloques constructor, Muñecas

### Embarques (2 unidades)
- **Embarque desde Shanghai** (Electrónicos y Hogar)
- **Embarque desde Ningbo** (Textiles y Juguetes)

## 🛠️ Tecnologías Utilizadas

| Tecnología | Versión | Uso |
|------------|---------|-----|
| **Python** | 3.8+ | Lenguaje principal |
| **PyQt6** | 6.6.1 | Framework de interfaz gráfica |
| **SQLite** | - | Base de datos relacional |
| **Pandas** | 2.1.4 | Manipulación de datos |
| **OpenPyXL** | 3.1.2 | Exportación a Excel |

## 📝 Estándares de Código

- **PEP 8:** Estilo de código Python
- **MVC:** Arquitectura Modelo-Vista-Controlador
- **Código limpio:** Principios de SOLID
- **Documentación:** Docstrings en funciones importantes

## 🔒 Seguridad y Mejores Prácticas

- ✅ Validación de datos en formularios
- ✅ Confirmación para operaciones destructivas
- ✅ Manejo robusto de errores
- ✅ Integridad referencial en base de datos

## 🤝 Contribuciones

Las contribuciones son bienvenidas! Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 👨‍💻 Autor

**Desarrollado como solución integral para gestión de inventario en importaciones.**

## 🙏 Agradecimientos

- PyQt6 community por el excelente framework de interfaz gráfica
- Pandas y OpenPyXL por las herramientas de manipulación de datos
- Material Design guidelines por la inspiración en el diseño

## 📞 Soporte

Si encuentras algún problema o tienes sugerencias:
- 📧 Abre un issue en el repositorio
- 💬 Contacta al desarrollador
- 📖 Consulta la documentación

---

<div align="center">

**⭐ Si te gusta este proyecto, no olvides darle una estrella! ⭐**

Made with ❤️ by Importadora Logística Team

</div>