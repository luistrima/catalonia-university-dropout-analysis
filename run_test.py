import unittest
import os
import sys
import HTMLTestRunner

# Configurar rutas para encontrar los módulos y tests
sys.path.append(os.path.abspath("src"))
sys.path.append(os.path.abspath("test"))

def run_tests():
    # buscar todos los tests en la carpeta 'tests'
    loader = unittest.TestLoader()
    suite = loader.discover('test', pattern='test_*.py')
    
    # preparar carpeta de reportes
    report_dir = "reports"
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)
    
    # ejecutar y generar reporte HTML
    runner = HTMLTestRunner.HTMLTestRunner(
        log=True, verbosity=2, output='reports',
        title='PEC4 - Tests',
        description='Resultados de la ejecucion de tests para la PEC4 de programación para la ciencia de datos.',
        report_name='PEC4 tests'
    )
    result = runner.run(suite)
        
    print(f"\n Se han completado los tests en: {report_dir}")

if __name__ == '__main__':
    run_tests()