import unittest
import pandas as pd
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Importamos tus funciones de limpieza
from src.modulos.limpieza_datos import agrupar_datasets, fusionar_datasets, limpiar_y_fusionar

class TestLimpiezaDatos(unittest.TestCase):

    def setUp(self):
        # datos simulados de rendimiento
        self.df_rend = pd.DataFrame({
            'Curs Acadèmic': ['21-22', '21-22'],
            'Tipus universitat': ['Pública', 'Pública'],
            'Sigles': ['UB', 'UB'],
            'Tipus Estudi': ['Grau', 'Grau'],
            'Branca': ['Ciències', 'Ciències'],
            'Sexe': ['Dones', 'Dones'],
            'Integrat S/N': ['S', 'S'],
            'Nom Estudi': ['Matemàtiques', 'Física'],
            'Taxa rendiment': [80, 90],
            'Unitat': ['X', 'X']
        })

        # datos simulados de abandono
        self.df_aband = pd.DataFrame({
            'Curs Acadèmic': ['21-22'],
            'Tipus universitat': ['Pública'],
            'Sigles': ['UB'],
            'Tipus Estudi': ['Grau'],
            'Branca': ['Ciències'],
            'Sexe': ['Dones'],
            'Integrat S/N': ['S'],
            'Nom Estudi': ['General'],
            '% Abandonament a primer curs': [15.0]
        })

    def test_agrupar_datos(self):
        """Test: La agrupación calcula la media correctamente"""
        # agrupamos por columnas_agrupacion
        # cambiamos el nombre de la columna de abandono para que coincida
        self.df_aband.rename(columns={'% Abandonament a primer curs': 'Taxa abandonament'}, inplace=True)
        resultado1, _ = agrupar_datasets(self.df_rend, self.df_aband)

        # Verificamos que ha agrupado las 2 filas en 1
        self.assertEqual(len(resultado1), 1)
        # Verificamos que la media es 85
        self.assertEqual(resultado1['Taxa rendiment'].iloc[0], 85.0)

    def test_fusionar_datasets(self):
        """Test: El merge une correctamente por las columnas clave"""
        # Preparamos los datos agrupados primero
        # cambiamos el nombre de la columna de abandono para que coincida
        self.df_aband.rename(columns={'% Abandonament a primer curs': 'Taxa abandonament'}, inplace=True)
        resultado1, resultado2 = agrupar_datasets(self.df_rend, self.df_aband)

        # Ejecutamos fusión
        df_fusionado = fusionar_datasets(resultado1, resultado2)
        
        self.assertEqual(len(df_fusionado), 1)
        self.assertIn('Taxa rendiment', df_fusionado.columns)
        self.assertIn('Taxa abandonament', df_fusionado.columns)

    def test_limpieza_completa_integracion(self):
        """Test: Flujo completo de limpieza y fusión"""
        resultado = limpiar_y_fusionar(self.df_rend, self.df_aband)
        
        self.assertIsNotNone(resultado)
        self.assertFalse(resultado.empty)

if __name__ == '__main__':
    unittest.main()