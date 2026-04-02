"""
Módulo para cargar los datos
"""
import pandas as pd
import os

def cargar_dataset(ruta=None):
    """
    Carga un dataset
    
    Args:
        ruta (str, optional): Ruta al archivo Excel. Si no se proporciona,
        pregunta al usuario cuál dataset cargar.
    Returns:
        dataframe: el dataset cargado, o None si hay error.
    """
    
    if ruta is None:
        # imprimir opciones para que el usuario seleccione
        print("\n Selecciona dataset\n")
        print("0. Salir")
        print("1. Rendimiento Estudiantil (rendiment_estudiants.xlsx)")
        print("2. Tasa de Abandono (taxa_abandonament.xlsx)")
        
        
        # Leer opción del usuario
        opcion = input("\n Selecciona opción (0-2): ").strip()
        
        if opcion == "1":
            ruta = "data/rendiment_estudiants.xlsx"
        elif opcion == "2":
            ruta = "data/taxa_abandonament.xlsx"
        else:
            print("\n Saliendo sin cargar dataset.")
            return None
    
    try:
        if not os.path.exists(ruta):
            print(f"No se ha encontrado el archivo: {ruta}")
            return None
        
        df = pd.read_excel(ruta)
        return df
    
    except Exception as e:
        print(f"Error cargando archivo: {str(e)}")
        return None

def info_dataset(df):
    """
    Función para mostrar la información del dataset.
    
    Args:
        dataframe: dataframe a analizar.
    """
    print("\n")
    print("A continuación se muestra la información del dataset:")
    print("\n")

    # Mostrar las primeras 5 filas
    print("\n Primeras 5 filas del dataset:")
    print(df.head(5))
    
    # Mostrar las columnas del dataframe
    print("\n Columnas del dataframe:")
    for i, col in enumerate(df.columns, 1):
        print(f" {i}. {col}")
    
    # Mostrar la información (info())
    print("\n Información del dataset:")
    # print(f"Dimensiones: {df.shape[0]} filas × {df.shape[1]} columnas") # dimensiones
    # print(f"Memoria usada: {df.memory_usage().sum() / 1024:.2f} KB") # memoria usada
    print(df.info())