# Manual de usuario

## Introducción

Este manual explica cómo utilizar el simulador de mesa de ayuda interna de **Umbrella Corporation**.

El sistema está pensado para empleados internos que necesitan asistencia inicial ante problemas frecuentes de Soporte Técnico Nivel 1.

## Cómo iniciar el simulador

1. Abrir una terminal o consola.
2. Ingresar a la carpeta del proyecto:

```bash
cd chatbot-soporte-umbrella-corregido
```

3. Ejecutar:

```bash
python main.py
```

Al iniciar, el sistema mostrará el nombre de la mesa de ayuda y solicitará el nombre y apellido del empleado.

## Cómo elegir una categoría

Luego de ingresar el nombre, el sistema muestra una lista numerada de categorías:

```text
1. Internet
2. Correo electrónico
3. Impresoras
4. Contraseñas
5. Acceso a sistemas
```

El usuario debe escribir el número correspondiente a la categoría de su problema.

Si ingresa texto o un número inexistente, el sistema mostrará un mensaje de error y pedirá nuevamente la opción.

## Cómo elegir un problema frecuente

Después de seleccionar la categoría, el sistema muestra los problemas frecuentes asociados. Por ejemplo, si se elige Internet, el bot puede mostrar:

```text
1. Sin conexión a internet
2. Conexión lenta
3. No accede a la VPN
```

El usuario debe ingresar el número del problema que más se acerque a su situación.

## Cómo confirmar si la solución funcionó

Después de elegir la categoría y el problema frecuente, el sistema muestra una solución sugerida.

Luego pregunta:

```text
¿La solución resolvió el problema? (sí/no):
```

El usuario debe responder:

- `sí`, si la solución funcionó.
- `no`, si el problema continúa.

Si se ingresa otra respuesta, el sistema solicita nuevamente una respuesta válida.

## Cómo se genera un ticket

Cuando el usuario responde `no`, el sistema solicita una descripción breve del problema.

Con esa información se crea un ticket en el archivo `tickets.csv`. El ticket incluye:

- número de ticket,
- fecha de creación,
- nombre del empleado,
- categoría,
- problema,
- descripción,
- prioridad,
- estado inicial `Abierto`.

La prioridad se obtiene automáticamente desde la solución registrada en `soluciones.csv`.

## Ejemplo completo de conversación

```text
Mesa de Ayuda Interna - Umbrella Corporation
Soporte Técnico Nivel 1
Implementación: simulador local por consola
Ingrese su nombre y apellido: María Gómez

Categorías disponibles:
1. Internet
2. Correo electrónico
3. Impresoras
4. Contraseñas
5. Acceso a sistemas
Seleccione una categoría: 5

Problemas frecuentes de Acceso a sistemas:
1. No puede ingresar al sistema interno
2. No tiene permisos suficientes
3. El sistema muestra error
Seleccione un problema: 1

Solución sugerida:
Confirme que usa el enlace correcto, cierre sesión, borre caché del navegador e intente nuevamente.
Prioridad si se genera ticket: Alta

¿La solución resolvió el problema? (sí/no): no

Se generará un ticket para que Soporte Técnico Nivel 1 revise el caso.
Describa brevemente qué ocurre para registrar el ticket: Probé con otro navegador, pero el sistema sigue rechazando el ingreso.

Ticket generado correctamente.
Número de ticket: 1
Prioridad: Alta
Fecha: 2026-06-17
Estado: Abierto
```

## Cierre del caso

Si la solución sugerida resuelve el inconveniente, el sistema informa que el caso fue cerrado automáticamente. En ese caso no se genera un ticket, porque no se requiere intervención adicional del área de soporte.
