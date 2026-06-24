# Chatbot de Soporte Tecnico Nivel 1

## Descripcion

Este proyecto es un simulador por consola de una Mesa de Ayuda Interna para soporte tecnico de nivel 1.

La version actual esta preparada para un Trabajo Practico Integrador de Arquitectura y Sistemas Operativos. El objetivo es demostrar, dentro de una maquina virtual Linux, conceptos simples de ejecucion de procesos, manejo de archivos, rutas absolutas, logs y preparacion para servicios del sistema.

No es una aplicacion web y no utiliza frameworks ni librerias externas. Todo funciona con Python estandar.

## Requisitos

- Python 3.
- Una terminal Linux.
- Opcional: maquina virtual Ubuntu o Debian.

## Ejecucion en Linux

Desde la carpeta del proyecto:

```bash
python3 main.py
```

El modo normal pide:

1. Nombre del usuario.
2. Categoria del problema.
3. Problema frecuente.
4. Confirmacion sobre si la solucion resolvio el caso.
5. Descripcion para generar un ticket si el problema continua.

## Comandos disponibles

Ejecutar chatbot interactivo:

```bash
python3 main.py
```

Ejecutar demostracion automatica sin pedir entrada manual:

```bash
python3 main.py --demo
```

Mostrar estado del sistema:

```bash
python3 main.py --estado
```

Ejecutar modo preparado para systemd:

```bash
python3 main.py --servicio
```

Mostrar version:

```bash
python3 main.py --version
```

## Carpetas y archivos

El programa crea automaticamente las carpetas necesarias si no existen:

```text
chatbot-soporte/
├── main.py
├── README.md
├── data/
│   ├── soluciones.csv
│   └── tickets.csv
└── logs/
    └── chatbot.log
```

### data/

Contiene los archivos CSV usados como base de datos simple:

- `data/soluciones.csv`: categorias, problemas frecuentes, soluciones sugeridas y prioridad.
- `data/tickets.csv`: tickets generados cuando el problema no queda resuelto.

Si existen `soluciones.csv` o `tickets.csv` en la raiz del proyecto, el programa los copia a `data/` sin borrar los originales.

### logs/

Contiene el archivo:

- `logs/chatbot.log`

Alli se registran eventos importantes:

- inicio del programa;
- carga de archivos CSV;
- seleccion de categoria;
- seleccion de problema;
- solucion mostrada;
- ticket generado;
- estado del modo servicio;
- errores controlados;
- cierre del programa o del servicio.

## Modo servicio

El comando:

```bash
python3 main.py --servicio
```

inicia un proceso sin entrada manual. El programa escribe en `logs/chatbot.log` que el servicio esta activo y luego registra un mensaje periodico cada 60 segundos.

El proceso puede finalizarse con `Ctrl+C` o con una senal de finalizacion del sistema. El cierre queda registrado en el log.

Este modo queda preparado para que luego pueda integrarse con un archivo `.service` de systemd.

## Seguridad basica

- No se borran datos existentes.
- No se utilizan `eval` ni `exec`.
- No se guardan contrasenas ni datos sensibles.
- Las entradas del usuario se validan antes de continuar.
- El proyecto se mantiene simple para una demostracion educativa.

## Pruebas rapidas

Estos comandos permiten verificar el funcionamiento principal:

```bash
python3 main.py --version
python3 main.py --estado
python3 main.py --demo
python3 main.py
```
