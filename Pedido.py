class Pedido:
    def __init__(self):
        self.pedido = {}

    def agregarPedido(self, codigo, autor, titulo, precio, cantidad):
        if codigo not in self.pedido:
            self.pedido[codigo] = {"autor": autor, "titulo": titulo, "precio": precio, "cantidad": cantidad}
        else: 
            self.pedido[codigo]["cantidad"]+=cantidad
    
    def calcularTotalCompra(self, codigo, cantidad):
        if codigo in self.pedido:
            resultado = self.pedido[codigo]["precio"] * cantidad
            return resultado
    
    def eliminarProducto(self, codigo, cantidad):
        if cantidad < self.pedido[codigo]["cantidad"]:
            self.pedido[codigo]["cantidad"] -= cantidad
            print(f"{cantidad} artículo(s) fueron retirados de la cesta")
        else: 
            del self.pedido[codigo]
            print("Artículo eliminado del pedido")
        
    