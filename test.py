import unittest
from Pedido import Pedido

class Testing(unittest.TestCase):
    def setUp(self):
        self.pedido = Pedido()
        self.pedido.agregarPedido(1,"Julio Verne","Viaje al centro de la tierra", 2000,10)

    def test_agregarPedido(self):
        self.pedido.agregarPedido(2,"JJ Tolkien","El señor de los anillos", 1500, 20)
        self.assertIn('Julio Verne', self.pedido.pedido[1].values())
        self.assertIn(2, self.pedido.pedido)
    
    def test_calcularTotalCompra(self):
        calculo = self.pedido.calcularTotalCompra(1,10)
        self.assertEqual(calculo, 20000)
        calculo = self.pedido.calcularTotalCompra(1,5)
        self.assertEqual(calculo, 10000)

    def test_eliminarProducto(self):
        self.pedido.eliminarProducto(1,10)
        self.assertNotIn(1, self.pedido.pedido.values())

if __name__ == "__main__":
    unittest.main()