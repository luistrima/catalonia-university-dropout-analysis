"""
Módulo para análisis estadístico automatizado
"""

from datetime import datetime
import pandas as pd
import numpy as np
from scipy.stats import pearsonr, linregress
import json
import os


def crear_directorio_report():
    """Crea directorio para reportes si no existe."""
    if not os.path.exists('src/report'):
        os.makedirs('src/report')
        print("se ha creado src/report/")

def calcular_tendencia(df_rama, columna_metrica):
    """
    Calcula la tendencia temporal usando regresión lineal.
    Retorna: "creciente", "decreciente" o "estable".
    """
    # Agrupar por año académico
    rama_por_ano = df_rama.groupby('Curs Acadèmic').agg({
        columna_metrica: 'mean'
    }).reset_index()
    
    if len(rama_por_ano) < 2:
        return "datos_insuficientes"

    # Extraer listas de años y valores
    years = rama_por_ano['Curs Acadèmic'].tolist()
    valores = rama_por_ano[columna_metrica].tolist()
    
    # Calcular regresión lineal
    slope, intercept, r_value, p_value, std_err = linregress(
        range(len(years)),
        valores
    )

    # Interpretar pendiente (slope)
    if slope > 0.01:
        return "creciente"
    elif slope < -0.01:
        return "decreciente"
    else:
        return "estable"


def analyze_dataset(df):
    """
    Análisis estadístico completo del dataset.
    
    Args:
        df: dataframe fusionado
    """
    
    print("\n Iniciando análisis estadístico...")
    
    # crear el directorio para reportes
    crear_directorio_report()
    
    # sección metadata 
    metadata = {
        "fecha_analisis": datetime.now().strftime("%Y-%m-%d"),
        "num_registros": int(len(df)), # Convertimos a int nativo de Python
        "periodo_temporal": sorted(df['Curs Acadèmic'].unique().tolist())
    }

    # Estadísticas globales
    # Correlación de Pearson
    corr, p_value = pearsonr(
        df['Taxa abandonament'].dropna(), 
        df['Taxa rendiment'].dropna()
    )
    
    estadisticas_globales = {
        "abandono_medio": round(float(df['Taxa abandonament'].mean()), 2),
        "rendimiento_medio": round(float(df['Taxa rendiment'].mean()), 2),
        "correlacion_abandono_rendimiento": round(float(corr), 2)
    }

    # análisis por rama
    analisis_por_rama = {}
    
    # para los rankings posteriores
    resumen_ramas = [] 

    ramas = df['Branca'].unique()
    
    for rama in ramas:
        df_rama = df[df['Branca'] == rama]
        
        # a) Estadísticas descriptivas básicas
        mean_aband = df_rama['Taxa abandonament'].mean()
        mean_rend = df_rama['Taxa rendiment'].mean()
        
        # b) Cálculo de Tendencia (Regresión Lineal)
        tendencia_aband = calcular_tendencia(df_rama, 'Taxa abandonament')
        tendencia_rend = calcular_tendencia(df_rama, 'Taxa rendiment')
        
        # Construimos el diccionario de la rama
        stats_rama = {
            "abandono_medio": round(float(mean_aband), 2),
            "abandono_std": round(float(df_rama['Taxa abandonament'].std()), 2),
            "abandono_min": round(float(df_rama['Taxa abandonament'].min()), 2),
            "abandono_max": round(float(df_rama['Taxa abandonament'].max()), 2),

            "rendimiento_medio": round(float(mean_rend), 2),
            "rendimiento_std": round(float(df_rama['Taxa rendiment'].std()), 2),
            "rendimiento_min": round(float(df_rama['Taxa rendiment'].min()), 2),
            "rendimiento_max": round(float(df_rama['Taxa rendiment'].max()), 2),
            
            "tendencia_abandono": tendencia_aband,
            "tendencia_rendimiento": tendencia_rend,
            "años_anomalos": [] # Dejamos vacío según ejemplo
        }
        
        analisis_por_rama[rama] = stats_rama
        
        # Guardamos datos simplificados para calcular rankings después
        resumen_ramas.append({
            'rama': rama,
            'rendimiento': mean_rend,
            'abandono': mean_aband
        })
    
    # Rankings
    # Rama por Rendimiento (Descendente para mejor, Ascendente para peor)
    resumen_ramas.sort(key=lambda x: x['rendimiento'], reverse=True)
    print(resumen_ramas.sort(key=lambda x: x['rendimiento'], reverse=True))
    mejor_rendimiento = resumen_ramas[0]['rama']
    peor_rendimiento = resumen_ramas[-1]['rama']
    
    # Sort por Abandono (Descendente para mayor abandono, Ascendente para menor)
    resumen_ramas.sort(key=lambda x: x['abandono'], reverse=True)
    print(resumen_ramas.sort(key=lambda x: x['abandono'], reverse=True))
    mayor_abandono = resumen_ramas[0]['rama']
    menor_abandono = resumen_ramas[-1]['rama']

    rankings = {
        "mejor_rendimiento": [mejor_rendimiento],
        "peor_rendimiento": [peor_rendimiento],
        "mayor_abandono": [mayor_abandono],
        "menor_abandono": [menor_abandono]
    }
    
    # Informe final y jason
    informe_final = {
        "metadata": metadata,
        "estadisticas_globales": estadisticas_globales,
        "analisis_por_rama": analisis_por_rama,
        "ranking_ramas": rankings
    }
    
    
    # Guardar reporte
    print("\n Guardando reporte JSON...")
    ruta_reporte = 'src/report/analisi_estadistic.json'
    with open(ruta_reporte, 'w', encoding='utf-8') as f:
        json.dump(informe_final, f, indent=2, ensure_ascii=False)
    print(f"Reporte guardado: {ruta_reporte}")
    

    return informe_final