import unittest
from src.main import calculadora, sumar  # Importa las funciones necesarias

class TestMain(unittest.TestCase):

    def test_funcion_ejemplo(self):
        # Aquí puedes agregar pruebas para las funciones de main.py
        self.assertEqual(calculadora(5,4,sumar), 9)

    # Agrega más métodos de prueba según sea necesario

if __name__ == '__main__':
    unittest.main()