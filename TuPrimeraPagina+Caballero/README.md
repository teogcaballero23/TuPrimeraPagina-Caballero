# Blog Automotriz Caballero (Proyecto Django MVT)

Bienvenido a la entrega de preparacion de la pagina web para el proyecto final. Este proyecto modela un sistema de gestión para un blog/taller automotriz, con el fin de crear una comunidad informativa automotriz.

## Estructura y Funcionalidades
El proyecto cumple con el patrón MVT e incluye herencia de plantillas HTML. Se crearon 3 modelos en la base de datos:
1. **Autor**: Para registrar a los redactores.
2. **Vehiculo**: Para registrar los autos en el taller.
3. **Articulo**: Para publicar notas en el blog de la pagina.

## Orden de prueba recomendado:
Para probar correctamente las funcionalidades, siga estos pasos desde el menú de navegación superior:

1. **Cargar Vehículo:** Ingrese a esta sección y registre un auto nuevo (ej: Mercedes Benz c63, 2016; Peugeot 207, 2012).
2. **Cargar Autor / Artículo:** Puede probar cargar datos en estas secciones para verificar que los formularios y la base de datos guardan la información correctamente.
3. **Buscar Vehículo:** Diríjase al buscador e ingrese la marca o el modelo del auto que cargó en el Paso 1. El sistema filtrará la base de datos y le mostrará los resultados en pantalla.