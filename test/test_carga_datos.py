import unittest
from unittest.mock import patch
import pandas as pd
import sys
import os

# path para importar módulos desde src
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.modulos.carga_datos import cargar_dataset

class TestCargaDatos(unittest.TestCase):

    def setUp(self):
        # dataframe falso para simular lectura correcta
        self.df_mock = pd.DataFrame({'col1': [1, 2], 'col2': [3, 4]})

    @patch('src.modulos.carga_datos.pd.read_excel')
    @patch('src.modulos.carga_datos.os.path.exists')
    def test_carga_ruta_explicita(self, mock_exists, mock_read_excel):
        """Test: Cargar dataset pasando una ruta específica"""
        # Configuramos el mock para que diga "sí, el archivo existe"
        mock_exists.return_value = True
        mock_read_excel.return_value = self.df_mock
        
        # finción a testear
        df = cargar_dataset("ruta/inventada.xlsx")
        
        # verificaciones
        self.assertIsNotNone(df)
        self.assertEqual(df.shape, (2, 2))
        mock_read_excel.assert_called_once()

    @patch('src.modulos.carga_datos.input')
    @patch('src.modulos.carga_datos.pd.read_excel')
    @patch('src.modulos.carga_datos.os.path.exists')
    def test_carga_menu_opcion_1(self, mock_exists, mock_read, mock_input):
        """Test: Usuario selecciona opción 1 en el menú interactivo"""
        mock_input.return_value = '1'  # Simulamos que el usuario escribe "1"
        mock_exists.return_value = True
        mock_read.return_value = self.df_mock
        
        # Llamada sin argumentos, debe usar el menu
        df = cargar_dataset()
        
        self.assertIsNotNone(df)
        # Verificamos que intentó cargar el archivo de rendimiento
        args, _ = mock_read.call_args
        self.assertIn("rendiment_estudiants.xlsx", args[0])

if __name__ == '__main__':
    unittest.main()