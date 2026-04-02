"""
Módulo para  limpiar y fusionar lso datasets
"""
import pandas as pd
import numpy as np

def renombrar_columnas(df_abandono):
    """
    función para homogenizar los nombres de las columnas del dataset de abandono para que coincidan con
    el dataset de rendimiento.
    """
    
    #mapeo de columnas a renombrar en taxa_abandonament
    mapeo = {
        'Naturalesa universitat responsable': 'Tipus universitat',
        'Universitat Responsable': 'Universitat',
        'Sexe Alumne': 'Sexe',
        'Tipus de centre': 'Integrat S/N',
        '% Abandonament a primer curs': 'Taxa abandonament' # esta la renombramos por comodidad
    }
    
    #comprobamos las columnas en el dataframe y renombramos solo esas
    columnas_existentes = {k: v for k, v in mapeo.items() if k in df_abandono.columns}
    df_abandono = df_abandono.rename(columns=columnas_existentes)
    
    return df_abandono

def limpiar_porcentaje(df, columna):
    """
    función para limpiar el porcentaje de la columna taxa abandonament de '15.3%' a float 0.153
    Así podemos agrupar y calcular medias
    """
    
    if columna in df.columns:
        if df[columna].dtype == 'object':
            df[columna] = df[columna].str.replace('%', '').astype(float) / 100
        
        print(f"Limpiada columna: {columna}")
    
    return df

def eliminar_columnas(df):
    """
    función que elimina columnas innecesarias del dataset.
    """
    
    columnas_eliminar = [
        'Universitat', 'Unitat',
        'Crèdits ordinaris superats',
        'Crèdits ordinaris matriculats',
        'Codi Estudi',
        'Estudi'
    ]
    
    #comprobamos que las columnas a eliminar existen en el dataframe y las eliminamos
    #de esta manera no hace falta separar las columnas por dataset
    columnas_a_eliminar = [col for col in columnas_eliminar if col in df.columns]
    
    if columnas_a_eliminar:
        df = df.drop(columns=columnas_a_eliminar)
    
    return df


# def agrupar_datos(df, metrica):
#     """
#     función para agrupar columnas con las mismas características y
#     calcular el rendimiento medio.
#     """
    
#     columnas_grupo = [
#         'Curs Acadèmic', 'Tipus universitat', 'Sigles',
#         'Tipus Estudi', 'Branca', 'Sexe', 'Integrat S/N'
#     ]
    
#     #comprobamos que las columnas de grupo existen en el dataframe
#     columnas_grupo = [col for col in columnas_grupo if col in df.columns]
    
#     #df_agrupado = df.groupby(columnas_grupo)[metrica].mean()
#     df_agrupado = df.groupby(columnas_grupo)[metrica].mean().reset_index()
#     print("\n Datos agrupados:")
#     print(df_agrupado.head())
    
#     return df_agrupado

def limpiar_dataset(df_rendimiento, df_abandono):
    """
    función para limpiar los datasets y los fusiona.
    """
    
    print("\n Se ha iniciado la limpieza de datos...")
    
    # 2.1. Renombrar columnas
    print("\n Renombrando columnas...")
    df_abandono = renombrar_columnas(df_abandono)

    # Limpiar porcentajes de la columna 'Taxa abandonament'
    print("\n Limpiando porcentajes...")
    df_abandono = limpiar_porcentaje(df_abandono, 'Taxa abandonament')
    
    # 2.2. Eliminar columnas innecesarias
    print("\n Eliminando columnas innecesarias...")
    df_rendimiento = eliminar_columnas(df_rendimiento)
    df_abandono = eliminar_columnas(df_abandono)
    
    return df_rendimiento, df_abandono

def agrupar_datasets(df_rendimiento, df_abandono):
    """
    función para agrupa los datasets por las columnas que comparten características y
    calcular la media de Taxa rendiment y Taxa abandonament
    
    Args:
        df_rendimiento: dataframe de rendimiento
        df_abandono: dataframe de abandono
    
    Returns:
        df_rend_agrupado: dataframe de rendimiento agrupado
        df_aban_agrupado: dataframe de abandono agrupado
    """
    # columans por las que tenemos que agrupar
    columnas_agrupacion = [
        'Curs Acadèmic', 
        'Tipus universitat', 
        'Sigles', 
        'Tipus Estudi', 
        'Branca', 
        'Sexe', 
        'Integrat S/N'
    ]

    # Agrupar rendimiento
    if 'Taxa rendiment' in df_rendimiento.columns:
        #df_rend_agrupado = df_rendimiento.groupby(['Curs Acadèmic', 'Branca'])['Taxa rendiment'].mean().reset_index()
        df_rend_agrupado = df_rendimiento.groupby(columnas_agrupacion)['Taxa rendiment'].mean().reset_index()
        print(f"\n dataset de rendimiento agrupado: {df_rend_agrupado.shape[0]} registros")
        print(df_rend_agrupado.head())
    else:
        print("\n No se ha encontrado columna 'Taxa rendiment'")
        return None
    
    # Agrupar abandono
    if 'Taxa abandonament' in df_abandono.columns:
        # df_aban_agrupado = df_abandono.groupby(['Curs Acadèmic', 'Branca'])['Taxa abandonament'].mean().reset_index()
        df_aban_agrupado = df_abandono.groupby(columnas_agrupacion)['Taxa abandonament'].mean().reset_index()
        print(f"\n dataset de abandono agrupado: {df_aban_agrupado.shape[0]} registros")
        print(df_aban_agrupado.head())
    else:
        print("\n No se ha encontrado columna 'Taxa abandonament'")
        return None

    return df_rend_agrupado, df_aban_agrupado

def fusionar_datasets(df_rendimiento, df_abandono):
    """
    función para fusionar los datasets agrupados

    args:
        df_rendimiento: dataframe de rendimiento agrupado
        df_abandono: dataframe de abandono agrupado
        
    returns:
        df_fusionado: dataframe fusionado
    """
    #     # Fusionar los dos datasets por Curs Acadèmic y Branca
    # df_fusionado = pd.merge(
    #     df_rend_agrupado,
    #     df_aban_agrupado,
    #     on=['Curs Acadèmic', 'Branca'],
    #     how='inner'
    # )
    
    # fusionar los dos datasets por todas las columnas comunes
    # calcular las columnas comunes
    col_comunes = set(df_rendimiento.columns).intersection(set(df_abandono.columns))
    print(f"\n Columnas comunes para la fusión: {col_comunes}")
    list_col_comunes = list(col_comunes)

    df_fusionado = pd.merge(
        df_rendimiento,
        df_abandono,
        on=list_col_comunes,
        how='inner'
    )

    print(f"el dataset fusionado tiene {df_fusionado.shape[0]} registros y {df_fusionado.shape[1]} columnas")
    
    return df_fusionado

def limpiar_y_fusionar(df_rendimiento, df_abandono):
    """
    función para limpiar y fusionar los datasets de rendimiento y abandono.
    
    Args:
        df_rendimiento: dataframe de rendimiento
        df_abandono: dataframe de abandono
    
    Returns:
        df_fusionado: dataframe fusionado
    """
    
    # Limpiar datasets
    df_rendimiento, df_abandono = limpiar_dataset(df_rendimiento, df_abandono)
    
    # Agrupar datasets
    df_rend_agrupado, df_aban_agrupado = agrupar_datasets(df_rendimiento, df_abandono)
    
    # Fusionar datasets
    df_fusionado = fusionar_datasets(df_rend_agrupado, df_aban_agrupado)
    
    return df_fusionado