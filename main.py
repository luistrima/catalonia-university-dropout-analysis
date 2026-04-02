"""
Programa principal main.py, es el punto de entrada para todos los ejercicios de la PEC4
"""

import argparse
import sys
from src.modulos.carga_datos import cargar_dataset, info_dataset
from src.modulos.limpieza_datos import limpiar_y_fusionar
from src.modulos.visualizacion import generar_graficos
from src.modulos.analisis import analyze_dataset

def ejercicio_1():
    """
    función para ejecutar el ejercicio 1. Load dataset y EDA
    """
    print("\n")
    print("Ejecutando el Ejercicio 1. load dataset y EDA")
    print("\n")

    # Cargar dataset
    df = cargar_dataset()
    
    if df is not None:
        print(f"Se ha cargado el dataset con dimensiones: {df.shape[0]} filas × {df.shape[1]} columnas\n")
        
        # Información del dataset
        info_dataset(df)
        
        return df
    return None

def ejercicio_2(df_rendimiento=None, df_abandono=None):
    """
    función para ejecutar el ejercicio 2. limpieza de los datos y filtrado
    """
    print("\n")
    print("Ejecutnado Ejercicio 2. limpieza de los datos y filtrado")
    print("\n")
    
    if df_rendimiento is None:
        df_rendimiento = cargar_dataset("data/rendiment_estudiants.xlsx")
        #print(df_rendimiento.head())
        info_dataset(df_rendimiento)
    
    if df_abandono is None:
        df_abandono = cargar_dataset("data/taxa_abandonament.xlsx")
        #print(df_abandono.head())
        info_dataset(df_abandono)

    if df_rendimiento is not None and df_abandono is not None:
        df_fusionado = limpiar_y_fusionar(df_rendimiento, df_abandono)
        print(f"\n Se han limpiado y fusionado los dos datasets. El nuevo dataset fusionado tiene las siguientes dimensiones: {df_fusionado.shape[0]} filas × {df_fusionado.shape[1]} columnas")
        print(df_fusionado.head())
        return df_fusionado
    
    return None

def ejercicio_3(df_fusionado):
    """
    función para ejecutar el Ejercicio 3: Análisis Visual de Tendencias Temporales
    """
    print("\n")
    print("Ejecutando Ejercicio 3: Análisis Visual de Tendencias Temporales")
    print("\n")
    
    if df_fusionado is not None:
        generar_graficos(df_fusionado)
        print("\n Se han generado los gráficos en src/img/evolucion_Luis_Geovanny_Trivino_Macias.png")
    else:
        print("\n No hay datos fusionados")

def ejercicio_4(df_fusionado):
    """
    función para ejecutar el Ejercicio 4: Análisis estadístico automatizado
    """
    print("\n")
    print("Ejecutando Ejercicio 4: Análisis estadístico automatizado")
    print("\n")
    
    if df_fusionado is not None:
        analyze_dataset(df_fusionado)
        print("\n Se ha guardado el análisis en src/report/analisis_estadistico.json")
    else:
        print("No hay datos fusionados")


def main():
    """
    función principal que gestiona la ejecución de los ejercicios según los argumentos proporcionados
    por ejemplo si se ejecuta python main.py -ex 2, se ejecutan los ejercicios 1 y 2
    """
    parser = argparse.ArgumentParser(
        description="PEC4: Análisis de Rendimiento y Abandono Universitario",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
        Ejemplos de uso:
            python main.py              # Ejecuta todos los ejercicios
            python main.py -ex 1        # Ejecuta el ejercicio 1
            python main.py -ex 2        # Ejecuta hasta el ejercicio 2
            python main.py -ex 3        # Ejecuta hasta el ejercicio 3
            python main.py -ex 4        # Ejecuta hasta el ejercicio 4
            python main.py -h           # Muestra esta ayuda
        """
    )
    
    parser.add_argument(
        '-ex', '--ejercicio',
        type=int,
        choices=[1, 2, 3, 4],
        help='Número de ejercicio a ejecutar (ejecuta hasta ese número)'
    )
    
    args = parser.parse_args()

    print("\n")
    print("Ejecutando análisis de rendimiento y abandono universitario...\n")
    
    # Ejecutar ejercicios segun los argumentos introducidos
    num_ejercicio = args.ejercicio if args.ejercicio else 4 # si no se especifica, ejecutar todos los ejercicios
    
    # Variables para compartir y controlar si hay datos entre ejercicios
    #df_rendimiento = None
    df_fusionado = None
    
    try:
        # Ejercicio 1
        # solo ejecutamos si el numero de ejercicio es 1
        if num_ejercicio == 1:
            _ = ejercicio_1()
        
        # si es mayor a 1, ejecutamos la función de cargar datos pero no pregutnamos
        # Ejercicio 2
        if num_ejercicio >= 2:
            df_fusionado = ejercicio_2()
        
        # Ejercicio 3
        if num_ejercicio >= 3:
            ejercicio_3(df_fusionado)
        
        # Ejercicio 4
        if num_ejercicio >= 4:
            ejercicio_4(df_fusionado)
        
        print("\n")
        print("Se ha compeletado la ejecución de los ejercicios seleccionados.", )
        print("\n")
        
    except Exception as e:
        print(f"\n Error durante la ejecución: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()