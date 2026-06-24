# Texto corregido para integrar en el informe final

## Diseño técnico de la solución

La solución propuesta consiste en un chatbot de Soporte Técnico Nivel 1 para la empresa ficticia **Umbrella Corporation**. El objetivo del sistema es asistir a los empleados internos ante problemas técnicos frecuentes, reducir los tiempos de espera y registrar los casos que no puedan resolverse automáticamente.

La plataforma propuesta es **Telegram**, ya que permite crear bots de forma sencilla, gratuita y accesible. Sin embargo, para esta entrega se desarrolló un **simulador local por consola en Python**, con el objetivo de demostrar la lógica del proceso sin depender de configuraciones externas, tokens o conexión con una API real.

El lenguaje elegido es **Python**, porque permite trabajar de manera clara con estructuras condicionales, archivos CSV, validaciones de datos y lógica conversacional. Además, se adapta al nivel de una simulación académica y facilita la defensa oral del funcionamiento.

La arquitectura general de la solución se basa en la interacción entre tres componentes principales: el empleado interno, el chatbot y una base de datos simulada. El empleado inicia la consulta, el bot clasifica el problema, consulta el archivo `soluciones.csv` y muestra una posible solución. Si la solución no funciona, el sistema solicita una descripción y registra un nuevo ticket en `tickets.csv`.

## Base de datos simulada

La base de datos simulada está compuesta por dos archivos CSV compatibles con planillas de cálculo como Excel.

El archivo `soluciones.csv` funciona como base de conocimientos. Allí se almacenan las categorías de soporte, los problemas frecuentes, las soluciones sugeridas y la prioridad inicial que se asignará si el caso requiere derivación.

El archivo `tickets.csv` registra los casos que no pudieron resolverse automáticamente. Cada ticket incluye un identificador incremental, fecha de creación, empleado, categoría, problema, descripción, prioridad y estado inicial.

## Alcance corregido

El chatbot cubre las siguientes categorías de Soporte Técnico Nivel 1:

- Internet.
- Correo electrónico.
- Impresoras.
- Contraseñas.
- Acceso a sistemas internos.

Quedan fuera del alcance las reparaciones físicas complejas de hardware, instalaciones de software no autorizadas o incidentes que requieran intervención presencial especializada. En el caso de impresoras, el sistema solo contempla asistencia básica, como revisión de papel, cola de impresión, conexión o configuración predeterminada.

## Relación con BPMN

La lógica del simulador se mantiene alineada con el modelo BPMN To-Be. Las tareas del usuario corresponden al inicio de la consulta, selección de categoría, selección de problema, confirmación de resolución y descripción del inconveniente. Las tareas del sistema corresponden a mostrar el menú, validar entradas, consultar la base de conocimientos y registrar tickets.

Las compuertas de decisión principales son:

- ¿La categoría seleccionada es válida?
- ¿El problema seleccionado es válido?
- ¿La solución resolvió el inconveniente?
- ¿La descripción del problema está completa?

Si el problema se resuelve, el caso se cierra automáticamente y no se genera ticket. Si no se resuelve, el sistema genera un ticket para revisión del técnico de soporte.

## Frase sugerida para la defensa

El sistema fue desarrollado como un simulador local en Python, manteniendo la lógica conversacional que luego podría integrarse con Telegram. Para una implementación real, las entradas por consola serían reemplazadas por mensajes recibidos desde Telegram y las salidas por consola serían reemplazadas por respuestas del bot. La lógica de estados, consulta de soluciones y generación de tickets se mantendría igual.
