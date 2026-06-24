# Diccionario de datos

Este documento describe los datos utilizados por el simulador de chatbot de Soporte Técnico Nivel 1 de **Umbrella Corporation**.

El proyecto usa archivos CSV como base de datos simulada. Todos los archivos CSV utilizan el separador `;`, lo que facilita su apertura en planillas de cálculo como Excel.

## Archivo `soluciones.csv`

El archivo `soluciones.csv` contiene la base de conocimientos del bot. Allí se registran los problemas frecuentes y las respuestas sugeridas para cada categoría.

| Campo | Tipo de dato | Descripción | Ejemplo |
|---|---|---|---|
| `id_solucion` | Entero | Identificador único de cada solución registrada. | 1 |
| `categoria` | Texto | Área o tema general del incidente. | Internet |
| `problema` | Texto | Problema frecuente que puede seleccionar el empleado. | Sin conexión a internet |
| `solucion` | Texto | Instrucción sugerida para intentar resolver el problema. | Verifique el cable de red y reinicie el equipo. |
| `prioridad_sugerida` | Texto | Prioridad inicial que se asignará si se crea un ticket. | Media |

## Archivo `tickets.csv`

El archivo `tickets.csv` registra los casos que no fueron resueltos con la solución automática y que requieren revisión del área de soporte.

| Campo | Tipo de dato | Descripción | Ejemplo |
|---|---|---|---|
| `id_ticket` | Entero | Identificador único e incremental del ticket. | 1 |
| `fecha_creacion` | Fecha | Fecha en la que se generó el ticket, con formato AAAA-MM-DD. | 2026-06-17 |
| `empleado` | Texto | Nombre del empleado que realizó la consulta. | Juan Pérez |
| `categoria` | Texto | Categoría seleccionada por el usuario. | Internet |
| `problema` | Texto | Problema frecuente seleccionado por el usuario. | Sin conexión a internet |
| `descripcion` | Texto | Detalle adicional escrito por el empleado. | Reinicié el equipo, pero sigo sin conexión. |
| `prioridad` | Texto | Prioridad asociada al problema seleccionado. | Media |
| `estado` | Texto | Estado inicial del ticket. | Abierto |

## Variables y constantes principales del chatbot

| Variable o constante | Descripción |
|---|---|
| `SEPARADOR_CSV` | Define el carácter separador utilizado en los archivos CSV. |
| `ARCHIVO_SOLUCIONES` | Nombre del archivo donde se guardan las soluciones frecuentes. |
| `ARCHIVO_TICKETS` | Nombre del archivo donde se registran los tickets generados. |
| `CATEGORIAS` | Lista de categorías disponibles para la atención del usuario. |
| `SOLUCIONES_INICIALES` | Lista de soluciones cargadas por defecto si no existe `soluciones.csv`. |
| `ESTADO_INICIO` | Estado inicial de la conversación. |
| `ESTADO_SELECCIONAR_CATEGORIA` | Estado donde el usuario elige una categoría de soporte. |
| `ESTADO_SELECCIONAR_PROBLEMA` | Estado donde el usuario elige un problema frecuente. |
| `ESTADO_MOSTRAR_SOLUCION` | Estado donde el sistema muestra una solución sugerida. |
| `ESTADO_CONFIRMAR_RESOLUCION` | Estado donde el usuario indica si el problema fue resuelto. |
| `ESTADO_SOLICITAR_DESCRIPCION` | Estado donde el bot pide más detalle antes de generar el ticket. |
| `ESTADO_CREAR_TICKET` | Estado donde el sistema registra el caso en `tickets.csv`. |
| `ESTADO_FIN` | Estado final del proceso. |
| `empleado` | Nombre y apellido de la persona que solicita ayuda. |
| `soluciones` | Lista de registros leídos desde `soluciones.csv`. |
| `categoria` | Categoría seleccionada por el usuario. |
| `problemas` | Lista de problemas frecuentes filtrados por categoría. |
| `problema` | Problema elegido por el usuario. |
| `solucion` | Registro leído desde `soluciones.csv` que contiene la solución y la prioridad sugerida. |
| `caso_resuelto` | Valor lógico que indica si el usuario respondió que la solución funcionó. |
| `descripcion` | Texto ingresado por el usuario cuando el problema no fue resuelto. |
| `ticket` | Registro generado y guardado en `tickets.csv`. |

Estas variables permiten representar las distintas etapas del proceso de soporte: identificación del empleado, clasificación del incidente, sugerencia de solución, confirmación de resolución y registro del ticket si corresponde.
