# PEC4 - Programación para la ciencia de datos

## Descripción

Análisis de rendimiento académico y tasa de abandono en universidades de Cataluña.

**Objetivo:** Estudiar la relación entre la tasa de rendimiento y la tasa de abandono, agrupados por rama de estudio y curso académico.


## Datasets

### 1. **rendiment_estudiants.xlsx**
- Datos de rendimiento académico de estudiantes
- Columnas principales:
  - `Curs Acadèmic`: Año académico (ej: 19-20)
  - `Tipus universitat`: Tipo de universidad (PÚBLICA/PRIVADA)
  - `Branca`: Rama de estudio (Arts i humanitats, Ciències, etc.)
  - `Estudi`: Nombre específico del estudio
  - `Sexe`: Sexo del estudiante (HOME/DONA)
  - `Taxa rendiment`: Tasa de rendimiento (0-1)

### 2. **taxa_abandonament.xlsx**
- Datos de abandono a primer curso
- Columnas principales:
  - `Curs Acadèmic`: Año académico
  - `Branca`: Rama de estudio
  - `Estudi`: Nombre específico del estudio
  - `Sexe Alumne`: Sexo del estudiante
  - `% Abandonament a primer curs`: Porcentaje de abandono

## Estructura del Proyecto

```
PEC4_PROGRAMACION_DS/
├── src/
│   ├── modulos/
│   │   ├── __init__.py
│   │   ├── carga_datos.py        # Carga de archivos Excel
│   │   ├── limpieza_datos.py     # Limpieza y agrupación por rama
│   │   ├── visualizacion.py      # Generación de gráficos
│   │   └── analisis.py           # Análisis estadístico
│   ├── img/                      # Gráficos generados
│   └── report/                   # Reportes JSON
├── test/
│   ├── test_carga_datos.py       # Tests carga datos
│   ├── test_analisis/            # Tests analisis
│   └── test_limpieza_datos/      # Tests limpieza datos
├── data/                         # Archivos datasets en Excel
├── screenshots/                  # Capturas de los test pasados y raíz del proyecto
├── reports/                      # resultados de los tests (PEC 4 tests_*.html)
├── main.py                       # Punto de entrada
├── run_test.py                   # Punto de entrada de los test
├── requirements.txt              # Dependencias del entorno de python
├── LICENSE                       # Licencia bajo la que está protegido este proyecto
└── README.md                     # Este archivo
```

## Instalación y Ejecución

### 1. Crear Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```bash
python -m venv venv
source venv/bin/activate
```

### 2. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 3. Colocar Archivos Excel

Copia los archivos Excel en la carpeta `data/`:
```
data/
├── rendiment_estudiants.xlsx
└── taxa_abandonament.xlsx
```

### 4. Ejecutar el Programa

**Todos los ejercicios:**
```bash
python main.py
```

**Ejercicio específico:**
```bash
python main.py -ex 1    # Solo ejercicio 1
python main.py -ex 2    # Hasta ejercicio 2
python main.py -ex 3    # Hasta ejercicio 3
python main.py -ex 4    # Todos (igual que sin argumentos)
```

## Archivos Generados

### Gráficos
- `src/img/evolucion_Luis_Geovanny_Trivino_Macias.png`: Visualizaciones principales

### Reportes
- `src/report/analisi_estadistic.json`: Reporte completo en json

## Testing

Ejecutar tests:
```bash
python -m run_test
```

Tests disponibles:
- Usuario selecciona opción 1 en el menú interactivo (Ejercicio 1)
- Cargar dataset pasando una ruta específica
- La agrupación calcula la media correctamente
- Verifica que se genera el JSON con las claves correctas
- Merge une correctamente por las columnas clave
- Flujo completo de limpieza y fusión


## Autor
Luis Geovanny Triviño Macías


