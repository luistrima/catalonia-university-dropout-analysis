import unittest
from unittest.mock import patch, mock_open
import pandas as pd
import sys
import os
import json

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.modulos.analisis import analyze_dataset

class TestAnalisis(unittest.TestCase):

    def setUp(self):
        # dataset de prueba
        self.df = pd.DataFrame({
            'Curs Acadèmic': ['2020-21', '2021-22', '2022-23'],
            'Branca': ['Ciències', 'Ciències', 'Ciències'],
            'Taxa rendiment': [80.0, 82.0, 85.0],
            'Taxa abandonament': [10.0, 9.0, 8.0]
        })

    @patch('builtins.open', new_callable=mock_open)
    @patch('os.makedirs')
    @patch('json.dump')
    def test_generar_json(self, mock_json_dump, mock_makedirs, mock_file):
        """Test: Verifica que se genera el JSON con las claves correctas"""
        
        analyze_dataset(self.df)
        
        # Verificamos que se intentó escribir un json
        self.assertTrue(mock_json_dump.called)
        
        # Inspeccionamos el diccionario que se iba a guardar
        args, _ = mock_json_dump.call_args
        datos_json = args[0]
        
        # Validaciones
        self.assertIn('metadata', datos_json)
        self.assertIn('estadisticas_globales', datos_json)
        self.assertIn('analisis_por_rama', datos_json)
        self.assertIn('Ciències', datos_json['analisis_por_rama'])

if __name__ == '__main__':
    unittest.main()