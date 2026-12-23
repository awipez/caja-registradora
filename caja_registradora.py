
import unittest


class Producto:
    def __init__(self, codigo, nombre, precio, descuento=0):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.descuento = descuento

    def calcular_precio_con_descuento(self):
        return self.precio - (self.precio * self.descuento / 100)


class CajaRegistradora:
    def __init__(self, productos_disponibles):
        self.productos_disponibles = productos_disponibles
        self.productos_comprados = []
        self.subtotal = 0
        self.total_descuentos = 0
        self.total = 0

    def agregar_producto(self, codigo):
        if codigo not in self.productos_disponibles:
            raise ValueError("El producto no existe")

        producto = self.productos_disponibles[codigo]
        self.productos_comprados.append(producto)
        self.subtotal += producto.precio

    def calcular_subtotal(self):
        return self.subtotal

    def finalizar_compra(self):
        if not self.productos_comprados:
            raise ValueError("No hay productos en la compra")

        self.total = 0
        self.total_descuentos = 0

        for producto in self.productos_comprados:
            precio_final = producto.calcular_precio_con_descuento()
            self.total += precio_final
            self.total_descuentos += producto.precio - precio_final

        return self.total

    def calcular_cambio(self, dinero_recibido):
        if self.total <= 0:
            raise ValueError("Primero debe finalizar la compra")

        if dinero_recibido < self.total:
            raise ValueError("El dinero recibido es insuficiente")

        return dinero_recibido - self.total


# PRUEBAS UNITARIAS

class TestCajaRegistradora(unittest.TestCase):

    def setUp(self):
        self.productos = {
            "001": Producto("001", "Arroz", 100, 10),
            "002": Producto("002", "Aceite", 150, 5),
            "003": Producto("003", "Leche", 80, 0)
        }

        self.caja = CajaRegistradora(self.productos)

    def test_agregar_producto(self):
        self.caja.agregar_producto("001")
        self.assertEqual(len(self.caja.productos_comprados), 1)

    def test_calcular_subtotal(self):
        self.caja.agregar_producto("001")
        self.caja.agregar_producto("002")
        self.assertEqual(self.caja.calcular_subtotal(), 250)

    def test_producto_inexistente(self):
        with self.assertRaises(ValueError):
            self.caja.agregar_producto("999")

    
    def test_aplicar_descuentos(self):
        self.caja.agregar_producto("001")
        self.caja.agregar_producto("002")

        total = self.caja.finalizar_compra()

        self.assertAlmostEqual(total, 232.5)



    def test_calcular_cambio(self):
        self.caja.agregar_producto("001")
        self.caja.finalizar_compra()

        cambio = self.caja.calcular_cambio(100)

        self.assertAlmostEqual(cambio, 10)

    def test_pago_insuficiente(self):
        self.caja.agregar_producto("001")
        self.caja.finalizar_compra()

        with self.assertRaises(ValueError):
            self.caja.calcular_cambio(50)

    def test_compra_vacia(self):
        with self.assertRaises(ValueError):
            self.caja.finalizar_compra()


if __name__ == "__main__":
    unittest.main()

