"""
Módulo para generar gráficos y visualizaciones
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os


def crear_directorio_img():
    """Crea directorio para imágenes si no existe."""
    if not os.path.exists('src/img'):
        os.makedirs('src/img')
        print("se ha creado el directorio src/img/")


def generar_graficos(df_fusionado):
    """
    crea los gráficos de evolución de rendimiento y abandono.
    
    Args:
        df_fusionado: dataframe fusionado con las tasas de rendimiento y abandono
    """
    
    print("\n Generando gráficos de visualización...")
    
    crear_directorio_img()

    # ragrupamos el dataset fusionado por Curs Acadèmic y branca para 
    # no diferenciar por otros campos, por ejemplo, sexe
    df_grafico = df_fusionado.groupby(['Curs Acadèmic', 'Branca'])[
        ['Taxa rendiment', 'Taxa abandonament']].mean().reset_index()

    df_grafico['Taxa abandonament'] = df_grafico['Taxa abandonament'] * 100  # convertir a porcentaje

    #print(df_grafico.head())

    # lista de ramas únicas y preparar colores
    ramas = df_grafico['Branca'].unique()
    # Usamos el mapa de colores tab10
    colores = plt.cm.tab10(range(len(ramas)))

    # # Configurar estilo
    # sns.set_style("whitegrid")
    # plt.rcParams['figure.figsize'] = (16, 12)
    # plt.rcParams['font.size'] = 10
    
    # Crear figura con subplots
    fig, ax = plt.subplots(2, 1, figsize=(14, 10))
    fig.suptitle('ANÁLISIS RENDIMIENTO Y ABANDONO EN ESTUDIOS UNIVERSITARIOS', 
                 fontsize=16, fontweight='bold', y=0.995)

    # Gráfico 1 rendimiento por Rama
    for i, rama in enumerate(ramas):
        datos_rama = df_grafico[df_grafico['Branca'] == rama]
        ax[0].plot(
            datos_rama['Curs Acadèmic'], 
            datos_rama['Taxa rendiment'], 
            marker='s', # Cuadrados para diferenciar visualmente
            label=rama, 
            color=colores[i], 
            linewidth=2
        )
    # legenda y etiquetas del gráfico 1
    ax[0].set_title('Evolución de la Tasa de Rendimiento por Curso Académico', fontsize=14, fontweight='bold')
    ax[0].set_ylabel('Tasa Rendimiento Media', fontsize=12)
    ax[0].set_xlabel('Curso Académico', fontsize=12)
    ax[0].grid(True, linestyle='--', alpha=0.7)
    ax[0].legend(title='Rama de Conocimiento', bbox_to_anchor=(1.05, 1), loc='upper left')

    # Gráfico 2 abandono por Rama
    for i, rama in enumerate(ramas):
        datos_rama = df_grafico[df_grafico['Branca'] == rama]
        ax[1].plot(
            datos_rama['Curs Acadèmic'], 
            datos_rama['Taxa abandonament'], 
            marker='o', # Puntos en las líneas
            label=rama, # Etiqueta para la leyenda
            color=colores[i], # Color único
            linewidth=2
        )
    
    # legenda y etiquetas del gráfico 1
    ax[1].set_title('Evolución del % de Abandono por Curso Académico', fontsize=14, fontweight='bold')
    ax[1].set_ylabel('% Abandono Medio', fontsize=12)
    ax[1].set_xlabel('Curso Académico', fontsize=12)
    ax[1].grid(True, linestyle='--', alpha=0.7)
    ax[1].legend(title='Rama de Conocimiento', bbox_to_anchor=(1.05, 1), loc='upper left')


    # Guardar figura
    plt.tight_layout()
    ruta_imagen = 'src/img/evolucion_Luis_Geovanny_Trivino_Macias.png'
    plt.savefig(ruta_imagen, dpi=300, bbox_inches='tight')
    print(f"\n Imagen guardada en: {ruta_imagen}")