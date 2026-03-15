# Sistema de Monitoreo de Sistema - ADC Examen Parcial 2

Aplicación web Django para monitorear y recolectar métricas del sistema en tiempo real.

## Descripción del Proyecto

Esta es una aplicación web desarrollada en Django que permite monitorear las métricas del sistema operativo en tiempo real. El proyecto incluye las siguientes funcionalidades:

- **Monitoreo en tiempo real**: Visualización de uso de CPU, memoria y disco.
- **Recolección de snapshots**: Guardado de estados del sistema en una base de datos.
- **Historial de snapshots**: Visualización de los últimos 100 snapshots almacenados.
- **Soporte multiplataforma**: Funciona en Windows, Linux.

## Requisitos Previos

- Python 3.8
- pip
- Docker

### Instalar las dependencias

Las dependencias del proyecto se encuentran en el archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

Este archivo incluye:

- **Django>=4.2**: Framework web Python utilizado para construir la aplicación.
- **psutil**: Biblioteca para obtener información del sistema (CPU, memoria, disco, procesos).

## Ejecución del Proyecto

### Ejecución local

1. **Navegar al directorio del proyecto**:

   ```bash
   cd ADCExamenParcial2
   ```

2. **Realizar las migraciones de la base de datos**:

   ```bash
   python manage.py migrate
   ```

3. **Ejecutar el servidor de desarrollo**:

   ```bash
   python manage.py runserver
   ```

4. **Acceder a la aplicación**:

   Abre tu navegador y visita:
   - Panel de estado del sistema: http://127.0.0.1:8000/
   - Lista de snapshots: http://127.0.0.1:8000/historial/

### Ejecución con Docker

ejecutar la aplicación con Docker:

```bash
docker-compose up --build
```

La aplicación estará disponible en http://127.0.0.1:8000/

## Componentes del Proyecto

### Vistas (`sistema/views.py`)

El proyecto contiene tres vistas principales:

1. **system_status**: Muestra el estado actual del sistema (CPU, memoria, disco) en tiempo real.

2. **save_snapshot**: Guarda un snapshot con las métricas actuales del sistema en la base de datos y redirecciona al panel principal.

3. **snapshot_list**: Muestra los últimos 100 snapshots almacenados ordenados por fecha de creación (más recientes primero).

### Plantillas (`sistema/templates/`)

El proyecto incluye dos plantillas HTML:

1. **system_status.html**: Interfaz que muestra las métricas del sistema en tiempo real con un botón para guardar un snapshot.

2. **snapshot_list.html**: Tabla que presenta el historial de snapshots guardados con todos los detalles de CPU, memoria y disco.

### Lógica de Recolección (`sistema/utils.py`)

Este módulo contiene las funciones para recolectar las métricas del sistema:

- **get_cpu_usage_percent()**: Obtiene el porcentaje de uso de CPU.
- **get_memory_info()**: Recolecta información de memoria (total, usado, disponible, porcentaje).
- **get_disk_info()**: Obtiene información del disco (total, usado, libre, porcentaje).
- **get_system_info()**: Proporciona detalles de la plataforma (sistema operativo, versión, máquina, procesador, núcleos de CPU).

Estas funciones utilizan la biblioteca `psutil` para obtener los datos del sistema operativo y manejan errores de forma graceful en caso de que `psutil` no esté disponible.

### Modelos (`sistema/models.py`)

El modelo `Snapshot` define la estructura de datos para almacenar los snapshots:

- Timestamp de creación
- Métricas de CPU (porcentaje, núcleos lógicos y físicos)
- Métricas de memoria (total, usado, disponible en GB, porcentaje)
- Métricas de disco (total, usado, libre en GB, porcentaje)
- Información de la plataforma del sistema