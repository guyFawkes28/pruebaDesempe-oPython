## DESCRIPCION 

Sistema pensado parala gestion integral de una libreria:Manejo de productos(Inventario),Registro De Ventas
,Visualizacion de Inventario , Generar Ventas , Visualizar Historial de Ventas , Reportes Dinamicos con 
(top productos, ventas por autor).
Incluye validaciones avanzadas (entradas, stock) y actualizaciones automáticas de inventario al registrar ventas.

## CASO DE USO EPICA

Como encargado del área digital de una librería nacional, necesitas un sistema robusto que no solo permita registrar ventas y productos, sino también generar reportes detallados, aplicar descuentos por cliente, agrupar estadísticas por autor y evaluar el rendimiento del inventario con base en ventas.

### REQUISITOS FUNCIONALES

        1. Gestión del inventario
        ◦ CRUD completo (Registrar, Consultar, Actualizar, Eliminar productos).
        ◦ Cada producto almacena: titulo, autor, categoria, precio, cantidad/stock.

        2. Crear Venta y consulta de ventas
        ◦ Registrar ventas asociando: cliente, producto/vendido, cantidad, fecha.
        ◦ Validación de stock y actualización automática del inventario.

        3. Módulo de reportes
        ◦ Mostrar el Top 3 de productos más vendidos.
        ◦ Reporte de ventas totales agrupado por autor.

        4. Validaciones avanzadas
        ◦ Validar entradas: números positivos, formatos, campos obligatorios.
        ◦ No permitir ventas con stock insuficiente.

### CARACTERISTICAS PRINCIPALES

    • Persistencia De datos en archivo (JSON).
    • Módulos separados: 
        src/
            models/
                data.py
            services/
                inventory.py
                reports.py
                sales.py
            utils/
                validations.py
            views/
                viewMenu.py
            app.py

### Inicializar

Al momento de abrir este proyecto solo debes ir al archivo app.py y lo ejecutas despues de eso disfruta de este sistema.

### DESARROLADO
CAMILO MITNICK 


